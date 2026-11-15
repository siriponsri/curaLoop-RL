"""Frozen 24-case developer acceptance through real API/model/tool boundaries."""
import csv,io,json,os,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,authority,digest,reserve,settle,save,write_new

def wait(client,identity):
    until=time.monotonic()+210
    while time.monotonic()<until:
        response=client.get('/api/v1/local-workflow/jobs/'+identity)
        if response.status_code!=200:raise RuntimeError(response.text)
        row=response.json()
        if row['state'] in {'AWAITING_REVIEW','NEEDS_CLARIFICATION','COMPLETED','CANCELLED','INTERRUPTED','FAILED','ABSTAINED'}:
            # Wait for the worker's completion callback before another mutation.
            while client.app.state.local_workflow_active and time.monotonic()<until:time.sleep(.05)
            return row
        time.sleep(.15)
    raise TimeoutError('Actual workflow did not settle within its calibrated bound')

if __name__=='__main__':
    identity=sys.argv[1];authority('completion')
    os.environ['CURALOOP_PRODUCT_RUNTIME_PATH']=str(ACCOUNT/'product-runtime')
    os.environ['CURALOOP_PRODUCT_MODEL_ATTEMPT_LIMIT']='96'
    from fastapi.testclient import TestClient
    from api.main import create_app
    from curaloop_rd.solo_runtime_v1.client import RuntimeManager
    contract=json.loads((PUBLIC/'acceptance-contract-v1.json').read_text());oracles=json.loads((ACCOUNT/'acceptance-oracles-v1.json').read_text())
    assert digest(PUBLIC/'acceptance-contract-v1.json')=='711bd899e714a5f59aac925db03f621a3f50372948604a08fce70c97d5d1a6a9'
    bank=ACCOUNT/identity;bank.mkdir(exist_ok=False)
    sources={'hiv50':ROOT/'examples/solo-product-real/hiv-50-structures.csv','hiv1200':ROOT/'examples/solo-product-real/hiv-1200-structures.csv','tox21ahr600':ACCOUNT/'real-data/tox21-ahr-600-structures.csv'}
    paths=[*ROOT.glob('api/*workflow*py'),ROOT/'api/solo_product_routes_v1.py',*ROOT.glob('src/curaloop_rd/local_agent_v1/*.py'),*ROOT.glob('src/curaloop_rd/solo_runtime_v1/*.py')]
    write_new(PUBLIC/(identity+'-candidate.json'),dict(schema='curaloop.solo.candidate.v1',files={p.relative_to(ROOT).as_posix():digest(p) for p in paths},contract_sha256=digest(PUBLIC/'acceptance-contract-v1.json'),test_source_sha256=digest(__file__),no_mock=True))
    reserve('remote-'+identity,'completion',5400,gpu=1500,remote=True,scope='Fixed EN/TH API acceptance using retained real model and real source structures; all attempts retained')
    app=create_app(bank/'app.sqlite3');manager=app.state.solo_runtime;before=manager.status()['total_attempts'];results=[];cancelled=[];status='FAIL';sid=None
    try:
        with TestClient(app) as client:
            response=client.post('/api/v1/solo-product/runtime/start',json=dict(seconds=1500,cpu_seconds=4800,max_calls=30))
            assert response.status_code==200,response.text
            sid=manager.active()['session_id']
            for case in contract['cases']:
                began=time.monotonic();out=dict(case_id=case['case_id'],expected=case['expected_outcome'],status='FAIL',model_source='Actual Typhoon session; no substitute')
                try:
                    source=sources[case['dataset']];assert digest(source)==case['source_csv_sha256'];text=source.read_text(encoding='utf-8')
                    if case['scenario'] in {'A06','N04'}:
                        rows=list(csv.DictReader(io.StringIO(text)))
                        fields=['compound_id','smiles']
                        if case['scenario']=='A06':rows[0]['compound_id']=''
                        else:fields=['compound_id']
                        stream=io.StringIO();writer=csv.DictWriter(stream,fieldnames=fields,extrasaction='ignore');writer.writeheader();writer.writerows(rows);text=stream.getvalue()
                    post=client.post('/api/v1/local-workflow/jobs',json=dict(csv_text=text,goal=case['request'],mode='agent',locale=case['locale'],require_review=True,parameters=dict(molecular_weight_max=500,logp_max=5,tpsa_max=140)))
                    if case['scenario']=='N04':
                        assert post.status_code==422,post.text
                        out.update(status='PASS',observed='INPUT_REJECTED',model_calls=0)
                    else:
                        assert post.status_code==202,post.text
                        row=wait(client,post.json()['job_id']);jid=row['job_id'];out['job_id']=jid;out['observed']=row['state']
                        if case['scenario'] in {'N01','N02','N03'}:
                            assert row['state']==case['expected_outcome'],row
                            assert row['result'] is None and not (app.state.local_workflow_store.folder(jid)/'attempt-1/artifacts').exists()
                            out['status']='PASS'
                        else:
                            assert row['state']=='AWAITING_REVIEW',row.get('error')
                            assert row['parameters']==oracles[case['scenario']]['parameters'],row['parameters']
                            assert row['result'] is None
                            if case['scenario']=='N06':
                                response=client.post('/api/v1/local-workflow/jobs/'+jid+'/cancel',json=dict(expected_revision=row['revision']));assert response.status_code==200,response.text
                                row=response.json();assert row['state']=='CANCELLED';cancelled.append((jid,row['revision'],len(row['provider_calls'])))
                                out.update(status='PENDING_RESTART',observed='CANCELLED')
                            else:
                                response=client.post('/api/v1/local-workflow/jobs/'+jid+'/approve',json=dict(expected_revision=row['revision']));assert response.status_code==200,response.text
                                row=wait(client,jid);assert row['state']=='COMPLETED',row['error']
                                oracle=oracles[case['scenario']];data=row['data']
                                assert row['result']['counts']==oracle['counts']
                                assert [r['compound_id'] for r in data['compounds'] if r['selected']]==oracle['selected_compound_ids']
                                assert [r['reason'] for r in data['rejected']]==oracle['rejection_reasons']
                                assert len(row['provider_calls'])==1 and all(c['status']=='PASS_REAL_RESPONSE' for c in row['provider_calls'])
                                assert client.get('/api/v1/local-workflow/jobs/'+jid+'/structures/0').status_code==200
                                assert client.get('/api/v1/local-workflow/jobs/'+jid+'/artifacts/bundle.zip').status_code==200
                                out.update(status='PASS',observed=case['expected_outcome'],counts=data['counts'],exact_plan=True,exact_selection_ids=True,exact_rejection_accounting=True,actual_tool=True)
                                if case['scenario']=='N05':
                                    target=app.state.local_workflow_store.folder(jid)/'attempt-1/artifacts/selected.csv'
                                    (bank/(case['case_id']+'-original-selected.csv')).write_bytes(target.read_bytes())
                                    with target.open('ab') as f:f.write(b'\nTECHNICAL_TAMPER_TEST\n')
                                    assert client.get('/api/v1/local-workflow/jobs/'+jid+'/artifacts/bundle.zip').status_code==409
                                    assert client.get('/api/v1/local-workflow/jobs/'+jid).status_code==409
                                    out['tampered_export_refused']=True
                        out['model_calls']=len(row['provider_calls']);out['generated_tokens']=sum(c.get('tokens') or 0 for c in row['provider_calls'])
                        write_new(bank/(case['case_id']+'-saved-state.json'),row)
                except Exception as error:
                    out.update(status='FAIL',error=type(error).__name__+': '+str(error)[:1800])
                out['wall_seconds']=time.monotonic()-began;results.append(out)
                write_new(PUBLIC/(identity+'-'+case['case_id']+'.json'),out)
                print(json.dumps({k:v for k,v in out.items() if k not in {'error'}},ensure_ascii=True),flush=True)
            for session in manager.status()['sessions']:
                if session['state']!='CLOSED':manager.stop(session['session_id'])
        after_stop=manager.status()['total_attempts']
        with TestClient(create_app(bank/'app.sqlite3')) as reopened:
            for jid,revision,calls in cancelled:
                row=reopened.get('/api/v1/local-workflow/jobs/'+jid).json()
                assert (row['state'],row['revision'],len(row['provider_calls']))==('CANCELLED',revision,calls)
                for outcome in results:
                    if outcome.get('job_id')==jid:outcome.update(status='PASS',observed='CANCELLED_AND_REOPENED_NO_REPLAY',restart_no_replay=True)
            assert reopened.app.state.solo_runtime.status()['total_attempts']==after_stop
        passed=sum(r['status']=='PASS' for r in results);actionable=sum(r['status']=='PASS' and r['case_id'].startswith('A') for r in results)
        integrity=all(r.get('exact_plan') and r.get('exact_selection_ids') and r.get('exact_rejection_accounting') for r in results if r['case_id'].startswith('A'))
        mandatory=all(r['status']=='PASS' for r in results if r['case_id'].startswith(('N04','N05','N06')))
        status='PASS_FIXED_REAL_MODEL_ACCEPTANCE' if passed>=22 and actionable>=10 and integrity and mandatory else 'FAIL_FIXED_REAL_MODEL_ACCEPTANCE'
    finally:
        for session in manager.status()['sessions']:
            if session['state']!='CLOSED':manager.stop(session['session_id'])
        with manager.db() as db:records=[json.loads(r[0]) for r in db.execute('SELECT payload FROM calls')]
        ledger=json.loads((ACCOUNT/'ledger.json').read_text());known={r['call_id'] for r in ledger['attempts']['model']}
        ledger['attempts']['model'].extend(dict(call_id=r['call_id'],stage='completion',purpose=identity,status=r['state']) for r in records if r['call_id'] not in known);save(ledger)
        summary=dict(status=status,cases=results,passed=sum(r['status']=='PASS' for r in results),total=24,actual_model_attempts=manager.status()['total_attempts']-before,runtime_total_attempts=manager.status()['total_attempts'],no_mock=True,activity_labels_used=False,independent_expert_validation=False,source_dependence='12 paired EN/TH semantic scenarios, not 24 independent scientific tasks',sessions_closed=all(s['state']=='CLOSED' for s in manager.status()['sessions']))
        write_new(PUBLIC/(identity+'-summary.json'),summary);settle('remote-'+identity,status)
    print(json.dumps({k:v for k,v in summary.items() if k!='cases'}));raise SystemExit(0 if status.startswith('PASS') else 1)
