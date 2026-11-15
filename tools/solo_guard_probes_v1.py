"""Actually exhaust dedicated product CPU/wall leases; no model requests."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ACCOUNT,PUBLIC,reserve,settle,write_new
from curaloop_rd.solo_runtime_v1.client import RuntimeManager

if __name__=='__main__':
    reserve('remote-product-guard-probes-v1','baseline',600,gpu=180,remote=True,scope='Two actual dedicated CPU/wall watchdog probes; zero inference')
    manager=RuntimeManager(ACCOUNT/'product-runtime',lifetime_limit=96);results=[];status='FAIL'
    try:
        for kind,wall,cpu in [('cpu',60,30),('wall',30,60)]:
            sid=None
            try:
                manager.start(seconds=wall,cpu_seconds=cpu,max_calls=1,probe=True)
                sid=manager.active()['session_id']
                result=manager.probe(sid,kind)
                assert result['status']=='PASS_WATCHDOG_ACTUALLY_TERMINATED_CONTAINER'
                results.append(result)
            finally:
                for row in manager.status()['sessions']:
                    if row['state']!='CLOSED':manager.stop(row['session_id'])
        status='PASS_REAL_CPU_AND_WALL_HARD_STOP'
    finally:
        write_new(PUBLIC/'runtime-guard-probes-v1.json',dict(status=status,results=results,model_calls=0,sessions=manager.status()))
        settle('remote-product-guard-probes-v1',status)
    print(status)
