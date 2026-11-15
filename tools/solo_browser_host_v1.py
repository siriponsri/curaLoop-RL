"""Bounded local server for actual browser QA; explicit UI model start only."""
import json,os,subprocess,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,reserve,settle,save,write_new
from curaloop_rd.solo_runtime_v1.client import RuntimeManager
if __name__=='__main__':
    reserve('remote-browser-session-v1','verification',3600,gpu=900,remote=True,scope='At most one UI-started 900-second model session for actual browser workflow; no automatic inference')
    folder=ACCOUNT/'browser-v1';folder.mkdir(exist_ok=False);marker=folder/'finish-requested.txt'
    env=dict(os.environ,CURALOOP_PRODUCT_RUNTIME_PATH=str(ACCOUNT/'product-runtime'),CURALOOP_PRODUCT_MODEL_ATTEMPT_LIMIT='96')
    command=[sys.executable,str(ROOT/'scripts/solo_product.py')];manager=RuntimeManager(ACCOUNT/'product-runtime',lifetime_limit=96)
    old={s['session_id'] for s in manager.status()['sessions']};before=manager.status()['total_attempts'];result={'status':'FAIL'}
    try:
        start=subprocess.run(command+['start','--data',str(folder/'data'),'--port','8765'],cwd=ROOT,env=env,capture_output=True,text=True,timeout=40)
        write_new(folder/'launcher-start.json',dict(exit_code=start.returncode,stdout=start.stdout,stderr=start.stderr));assert start.returncode==0,start.stderr
        print('BROWSER_HOST_READY http://127.0.0.1:8765/workflow',flush=True)
        until=time.monotonic()+1050
        while not marker.exists() and time.monotonic()<until:time.sleep(.5)
        assert marker.exists(),'Browser review exceeded its bounded host lease'
        result={'status':'PASS_BOUNDED_BROWSER_HOST_LIFECYCLE'}
    finally:
        for row in manager.status()['sessions']:
            if row['session_id'] not in old and row['state']!='CLOSED':manager.stop(row['session_id'])
        stop=subprocess.run(command+['stop','--data',str(folder/'data')],cwd=ROOT,env=env,capture_output=True,text=True,timeout=45)
        write_new(folder/'launcher-stop.json',dict(exit_code=stop.returncode,stdout=stop.stdout,stderr=stop.stderr));result.update(stop_exit_code=stop.returncode,actual_model_attempts=manager.status()['total_attempts']-before)
        with manager.db() as db:records=[json.loads(r[0]) for r in db.execute('SELECT payload FROM calls')]
        ledger=json.loads((ACCOUNT/'ledger.json').read_text());known={r['call_id'] for r in ledger['attempts']['model']}
        ledger['attempts']['model'].extend(dict(call_id=r['call_id'],stage='verification',purpose='browser-v1',status=r['state']) for r in records if r['call_id'] not in known);save(ledger)
        write_new(PUBLIC/'browser-host-v1.json',result);settle('remote-browser-session-v1',result['status'])
    print(json.dumps(result))
