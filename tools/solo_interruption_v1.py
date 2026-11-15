"""Kill only our live server handle, recover without replay, explicitly resume a real model job."""
import json,os,subprocess,sys,time,urllib.request,urllib.error
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,reserve,settle,save,write_new
from curaloop_rd.solo_runtime_v1.client import RuntimeManager
PORT=8768
def call(path,body=None):
    request=urllib.request.Request(f'http://127.0.0.1:{PORT}'+path,data=None if body is None else json.dumps(body).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(request,timeout=240) as response:return json.loads(response.read())
def ready(process):
    for _ in range(100):
        assert process.poll() is None,'Owned server exited; inspect retained logs'
        try:call('/api/v1/health');return
        except (OSError,urllib.error.URLError):time.sleep(.15)
    raise TimeoutError('Owned server did not start')
def wait_job(jid,state):
    for _ in range(1400):
        row=call('/api/v1/local-workflow/jobs/'+jid)
        if row['state']==state:return row
        if row['state'] in {'FAILED','ABSTAINED'}:raise RuntimeError(str(row.get('error')))
        time.sleep(.15)
    raise TimeoutError('Expected live job state not reached: '+state)
if __name__=='__main__':
    reserve('remote-live-interruption-v1','verification',2400,gpu=700,remote=True,scope='Actual in-flight server interruption, explicit runtime cleanup and new real model attempt after restart')
    folder=ACCOUNT/'live-interruption-v1';folder.mkdir(exist_ok=False)
    env=dict(os.environ,PYTHONPATH=os.pathsep.join([str(ROOT/'src'),str(ROOT)]),CURALOOP_SOLO_STOP_TOKEN='owned-regression-stop-token',CURALOOP_PRODUCT_RUNTIME_PATH=str(ACCOUNT/'product-runtime'),CURALOOP_PRODUCT_MODEL_ATTEMPT_LIMIT='96',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
    manager=RuntimeManager(ACCOUNT/'product-runtime',lifetime_limit=96);before=manager.status()['total_attempts'];process=None;result={'status':'FAIL'}
    def start(number):
        with (folder/f'server-{number}.stdout.log').open('ab') as out,(folder/f'server-{number}.stderr.log').open('ab') as err:
            process=subprocess.Popen([sys.executable,str(ROOT/'scripts/solo_product.py'),'serve','--data',str(folder/'data'),'--port',str(PORT)],cwd=ROOT,env=env,stdout=out,stderr=err)
        ready(process);return process
    try:
        process=start(1)
        call('/api/v1/solo-product/runtime/start',dict(seconds=300,cpu_seconds=900,max_calls=2))
        row=call('/api/v1/local-workflow/jobs',dict(csv_text=(ROOT/'examples/solo-product-real/hiv-50-structures.csv').read_text(),mode='agent',require_review=True,goal='MW <= 500 g/mol, LogP <= 5, TPSA <= 140 square angstrom',locale='en'))
        jid=row['job_id'];row=wait_job(jid,'PLANNING')
        until=time.monotonic()+10
        while not row['provider_calls'] and time.monotonic()<until:time.sleep(.1);row=call('/api/v1/local-workflow/jobs/'+jid)
        assert row['provider_calls'];time.sleep(4)
        # This handle was created here, never a PID inferred from a stale record.
        process.terminate();process.wait(timeout=15);write_new(folder/'pre-interruption-job.json',row)
        process=start(2);recovered=call('/api/v1/local-workflow/jobs/'+jid)
        assert recovered['state']=='INTERRUPTED' and recovered['attempt']==1 and len(recovered['provider_calls'])==1
        state=call('/api/v1/solo-product/runtime');assert state['total_attempts']==before+1
        assert any(s['state']=='RECOVERY_REQUIRED' for s in state['sessions'])
        time.sleep(1);assert call('/api/v1/solo-product/runtime')['total_attempts']==before+1
        for session in state['sessions']:
            if session['state']!='CLOSED':call('/api/v1/solo-product/runtime/'+session['session_id']+'/stop',{})
        call('/api/v1/solo-product/runtime/start',dict(seconds=300,cpu_seconds=900,max_calls=2))
        time.sleep(.2)
        call('/api/v1/local-workflow/jobs/'+jid+'/resume',dict(expected_revision=recovered['revision']))
        reviewed=wait_job(jid,'AWAITING_REVIEW');assert reviewed['attempt']==2
        time.sleep(.2);call('/api/v1/local-workflow/jobs/'+jid+'/approve',dict(expected_revision=reviewed['revision']))
        completed=wait_job(jid,'COMPLETED')
        assert completed['result']['counts']==dict(input_rows=50,valid=50,rejected=0,selected=30)
        assert len(completed['provider_calls'])==2
        assert call('/api/v1/solo-product/runtime')['total_attempts']==before+2
        write_new(folder/'post-resume-job.json',completed)
        result=dict(status='PASS_ACTUAL_RUNNING_INTERRUPTION_AND_EXPLICIT_REAL_MODEL_RESUME',job_id=jid,initial_attempt=1,resumed_attempt=2,no_implicit_replay=True,actual_attempts=2,first_attempt='INTERRUPTED_UNKNOWN_RETAINED',resumed_attempt_real_model=True,counts=completed['result']['counts'])
    finally:
        for session in manager.status()['sessions']:
            if session['state']!='CLOSED':manager.stop(session['session_id'])
        if process is not None and process.poll() is None:
            try:call('/api/v1/solo-product/shutdown',{'token':'owned-regression-stop-token'});process.wait(timeout=20)
            except Exception:process.terminate();process.wait(timeout=15)
        with manager.db() as db:records=[json.loads(r[0]) for r in db.execute('SELECT payload FROM calls')]
        ledger=json.loads((ACCOUNT/'ledger.json').read_text());known={r['call_id'] for r in ledger['attempts']['model']}
        ledger['attempts']['model'].extend(dict(call_id=r['call_id'],stage='verification',purpose='live-interruption-v1',status=r['state']) for r in records if r['call_id'] not in known);save(ledger)
        write_new(PUBLIC/'live-interruption-v1.json',result);settle('remote-live-interruption-v1',result['status'])
    print(json.dumps(result))
