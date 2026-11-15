"""Final no-code UI on preserved genuine browser-v2 jobs; no new model session."""
import json,os,subprocess,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,write_new
if __name__=='__main__':
    folder=ACCOUNT/'browser-final-v1';folder.mkdir(exist_ok=False);data=ACCOUNT/'browser-v2/data'
    env=dict(os.environ,CURALOOP_PRODUCT_RUNTIME_PATH=str(ACCOUNT/'product-runtime'),CURALOOP_PRODUCT_MODEL_ATTEMPT_LIMIT='96')
    command=[sys.executable,str(ROOT/'scripts/solo_product.py')]
    start=subprocess.run(command+['start','--data',str(data),'--port','8765'],cwd=ROOT,env=env,capture_output=True,text=True,timeout=40)
    write_new(folder/'start.json',dict(exit_code=start.returncode,stdout=start.stdout,stderr=start.stderr));assert start.returncode==0,start.stderr
    try:
        print('FINAL_BROWSER_READY http://127.0.0.1:8765/workflow',flush=True)
        until=time.monotonic()+1200
        while not (folder/'finish-requested.txt').exists() and time.monotonic()<until:time.sleep(.5)
        assert (folder/'finish-requested.txt').exists()
    finally:
        stop=subprocess.run(command+['stop','--data',str(data)],cwd=ROOT,env=env,capture_output=True,text=True,timeout=45)
        write_new(folder/'stop.json',dict(exit_code=stop.returncode,stdout=stop.stdout,stderr=stop.stderr));assert stop.returncode==0,stop.stderr
    write_new(PUBLIC/'browser-final-host-v1.json',dict(status='PASS_FINAL_BROWSER_HOST_LIFECYCLE',model_calls=0,model_started=False,data_source='Preserved genuine browser-v2 workflow store'))
