"""Engineering tests: real source structures; provider doubles do not count as model evidence."""
import csv
import json
import time
import zipfile
from pathlib import Path
import pytest
from fastapi.testclient import TestClient
from api.main import create_app
from curaloop_rd.local_agent_v1.engine import LocalWorkflowEngine
from curaloop_rd.local_agent_v1.store import JobStore
from curaloop_rd.local_agent_v1.bundle_versions import inspect_bundle
from curaloop_rd.solo_runtime_v1.backup import create_backup,restore_backup
from curaloop_rd.solo_runtime_v1.client import RuntimeManager,RuntimeConflict
from curaloop_rd.solo_runtime_v1.sources import ROOT,identify_source

CSV=(ROOT/'examples/solo-product-real/hiv-50-structures.csv').read_text(encoding='utf-8')
PARAMS=dict(molecular_weight_max=500,logp_max=5,tpsa_max=140)


class UnitPlan:
    """Explicit unit-test double, never a model acceptance response."""
    def __init__(self,action='compute'):self.action=action;self.calls=[]
    def available(self):return True
    def generate(self,cid,messages):
        self.calls.append(cid)
        return dict(raw=json.dumps(dict(action=self.action,parameters=PARAMS if self.action=='compute' else None,reason='Specify an exact limit')),model='UNIT_TEST_DOUBLE',tokens=0,wall_seconds=0)


def spec():return dict(csv_text=CSV,goal='MW <= 500 g/mol, LogP <=5, TPSA <=140 square angstrom',parameters=PARAMS,mode='agent',locale='en',require_review=True,source=identify_source(CSV))


def test_real_plan_requires_explicit_approval_and_actual_tool_executes(tmp_path):
    store=JobStore(tmp_path/'work');provider=UnitPlan();job=store.create(spec());engine=LocalWorkflowEngine(store,provider)
    paused=engine.run(job['job_id']);assert paused['state']=='AWAITING_REVIEW' and len(provider.calls)==1
    assert not (store.folder(job['job_id'])/'attempt-1/artifacts').exists()
    store.recover_interrupted();assert store.read(job['job_id'])['state']=='AWAITING_REVIEW'
    approved=store.update(job['job_id'],paused['revision'],state='APPROVED',detail='Explicit unit-test owner approval')
    done=engine.run(job['job_id']);assert done['state']=='COMPLETED',done['error'];assert done['result']['counts']==dict(input_rows=50,valid=50,rejected=0,selected=30)
    assert done['attempt']==1 and len(provider.calls)==1
    folder=store.folder(job['job_id'])/'attempt-1/artifacts'
    inspect_bundle(folder,done['result']['manifest_sha256'],done['result']['bundle_sha256'])
    report=json.loads((folder/'report.json').read_text());assert report['input_source']['status']=='VERIFIED_RETAINED_REAL_STRUCTURE_PROJECTION'


def test_clarification_never_executes_a_chemistry_tool(tmp_path):
    store=JobStore(tmp_path/'work');p=UnitPlan('clarify');job=store.create(spec());done=LocalWorkflowEngine(store,p).run(job['job_id'])
    assert done['state']=='NEEDS_CLARIFICATION' and done['parameters'] is None
    assert not (store.folder(job['job_id'])/'attempt-1/artifacts').exists()


def test_clarification_links_a_new_job_without_replacing_original(tmp_path):
    app=create_app(tmp_path/'app.sqlite3');provider=UnitPlan('clarify');app.state.local_workflow_provider=provider
    with TestClient(app) as client:
        row=client.post('/api/v1/local-workflow/jobs',json={k:v for k,v in spec().items() if k!='source'}).json()
        for _ in range(100):
            row=client.get('/api/v1/local-workflow/jobs/'+row['job_id']).json()
            if row['state']=='NEEDS_CLARIFICATION' and not app.state.local_workflow_active:break
            time.sleep(.02)
        original=row['job_id'];provider.action='compute'
        response=client.post('/api/v1/local-workflow/jobs/'+original+'/clarify',json=dict(expected_revision=row['revision'],goal='MW <=500 g/mol, LogP <=5, TPSA <=140 square angstrom'))
        assert response.status_code==202,response.text
        assert response.json()['spec']['parent_job_id']==original
        old=client.get('/api/v1/local-workflow/jobs/'+original).json()
        assert old['state']=='CANCELLED' and len(old['provider_calls'])==1
        assert response.json()['job_id']!=original


def test_reviewed_upload_refuses_extra_outcome_columns(tmp_path):
    app=create_app(tmp_path/'app.sqlite3')
    with TestClient(app) as client:
        text=CSV.replace('compound_id,smiles','compound_id,smiles,activity')
        result=client.post('/api/v1/local-workflow/jobs',json=dict(csv_text=text,require_review=True))
        assert result.status_code==422
        assert client.get('/api/v1/local-workflow/jobs').json()['items']==[]


def test_interrupted_work_is_marked_for_review_without_execution(tmp_path):
    store=JobStore(tmp_path/'work');row=store.create(spec())
    store.update(row['job_id'],row['revision'],state='COMPUTING',detail='Explicit interrupted-state technical fixture',attempt=1,process={'pid':123456})
    original=store.read(row['job_id']);store.recover_interrupted();restored=store.read(row['job_id'])
    assert restored['state']=='INTERRUPTED' and restored['process'] is None
    assert restored['attempt']==original['attempt'] and restored['provider_calls']==[]
    assert not (store.folder(row['job_id'])/'attempt-1').exists()


def test_capacity_refusal_creates_no_orphan_folder(tmp_path):
    from curaloop_rd.local_agent_v1.store import JobConflict
    store=JobStore(tmp_path/'work')
    for _ in range(32):store.create(spec())
    before={p.name for p in store.root.iterdir()}
    with pytest.raises(JobConflict):store.create(spec())
    assert before=={p.name for p in store.root.iterdir()}


def test_new_runtime_actions_refuse_external_origin(tmp_path):
    with TestClient(create_app(tmp_path/'app.sqlite3')) as client:
        response=client.post('/api/v1/solo-product/runtime/start',json={},headers={'Origin':'https://untrusted.example'})
        assert response.status_code==403


def test_no_code_restore_preserves_active_work_and_opens_verified_results(tmp_path):
    app=create_app(tmp_path/'app.sqlite3');store=app.state.local_workflow_store;s=spec();s.update(mode='deterministic',require_review=False)
    original=store.create(s);completed=LocalWorkflowEngine(store).run(original['job_id'])
    assert completed['state']=='COMPLETED'
    with TestClient(app) as client:
        backup=client.get('/api/v1/solo-product/backup');assert backup.status_code==200
        response=client.post('/api/v1/solo-product/restores',content=backup.content,headers={'Content-Type':'application/zip'})
        assert response.status_code==201,response.text
        copied=response.json();assert copied['model_calls']==0 and copied['originals_unchanged'] and copied['read_only']
        prefix='/api/v1/solo-product/restores/'+copied['workspace_id']
        restored=client.get(prefix+'/jobs/'+original['job_id']).json()
        assert restored['result']==completed['result'] and restored['revision']==completed['revision']
        assert client.get(prefix+'/jobs/'+original['job_id']+'/artifacts/report.html').status_code==200
        assert client.get(prefix+'/jobs/'+original['job_id']+'/structures/0').status_code==200
        assert client.get('/api/v1/solo-product/restores').json()['items'][0]['jobs']==1
        assert client.get(prefix+'/jobs/'+original['job_id']+'/artifacts/secrets.txt').status_code==404
        assert client.post('/api/v1/solo-product/restores',content=b'not a zip',headers={'Content-Type':'application/zip'}).status_code==422
        assert client.get('/api/v1/local-workflow/jobs/'+original['job_id']).json()['result']==completed['result']


def test_backup_restores_completed_real_data_and_refuses_overwrite_or_tamper(tmp_path):
    store=JobStore(tmp_path/'work');s=spec();s.update(mode='deterministic',require_review=False)
    row=store.create(s);done=LocalWorkflowEngine(store).run(row['job_id']);assert done['state']=='COMPLETED',done['error']
    p=tmp_path/'saved.zip';receipt=create_backup(store,p);assert receipt['runtime_sessions_included'] is False
    restored=tmp_path/'restored';r=restore_backup(p,restored);assert r['jobs']==1 and r['model_calls']==0
    reopened=JobStore(restored).read(row['job_id']);assert reopened==done
    with pytest.raises(ValueError,match='nonexistent'):restore_backup(p,restored)
    bad=tmp_path/'bad.zip'
    with zipfile.ZipFile(p) as source,zipfile.ZipFile(bad,'w') as dest:
        for name in source.namelist():dest.writestr(name,source.read(name)+(b'tampered' if name.endswith('selected.csv') else b''))
    with pytest.raises(ValueError,match='identity'):restore_backup(bad,tmp_path/'bad-restore')
    assert not (tmp_path/'bad-restore').exists() and store.read(row['job_id'])==done


def test_input_source_does_not_credit_a_modified_dataset():
    assert identify_source(CSV)['status'].startswith('VERIFIED')
    assert identify_source(CSV+'\n')['status']=='USER_PROVIDED_OR_EDITED_SOURCE_UNVERIFIED'


def test_new_api_real_samples_review_and_paused_cancellation(tmp_path,monkeypatch):
    monkeypatch.delenv('CURALOOP_PRODUCT_RUNTIME_PATH',raising=False)
    app=create_app(tmp_path/'app.sqlite3');p=UnitPlan();app.state.local_workflow_provider=p
    with TestClient(app) as client:
        samples=client.get('/api/v1/solo-product/samples').json();assert len(samples['items'])==2 and samples['scientific_synthetic_values'] is False
        text=client.get('/api/v1/solo-product/samples/hiv50').text;assert text==CSV
        assert list(next(csv.DictReader(text.splitlines())))==['compound_id','smiles']
        response=client.post('/api/v1/local-workflow/jobs',json={k:v for k,v in spec().items() if k!='source'});assert response.status_code==202,response.text
        identity=response.json()['job_id']
        for _ in range(100):
            row=client.get('/api/v1/local-workflow/jobs/'+identity).json()
            if row['state']=='AWAITING_REVIEW':break
            time.sleep(.02)
        assert row['state']=='AWAITING_REVIEW'
        cancelled=client.post('/api/v1/local-workflow/jobs/'+identity+'/cancel',json={'expected_revision':row['revision']});assert cancelled.json()['state']=='CANCELLED'
        assert client.get('/api/v1/solo-product/backup').status_code==200
        assert client.post('/api/v1/solo-product/runtime/start',json={'ssh_host':'outside'}).status_code==422


def test_runtime_recovery_never_reactivates_an_old_session(tmp_path):
    manager=RuntimeManager(tmp_path/'runtime',lifetime_limit=96)
    row=dict(session_id='a'*32,state='ACTIVE',expires_epoch=time.time()+100,max_calls=2,model='unit',model_digest='unit',gpu_uuid='unit')
    with manager.db() as db:db.execute('INSERT INTO sessions VALUES (?,?,?)',(row['session_id'],row['state'],json.dumps(row)))
    manager.recover();assert manager.status()['sessions'][0]['state']=='RECOVERY_REQUIRED'
    with pytest.raises(RuntimeConflict):manager.active()
