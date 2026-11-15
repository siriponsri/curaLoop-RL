"""Final product and legacy web API checks with retained raw logs."""
import json,subprocess,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,write_new
if __name__=='__main__':
    identity=sys.argv[1];folder=ACCOUNT/'checks'/identity;folder.mkdir(parents=True,exist_ok=False)
    tests=['test_local_workflow_api_v1.py','test_local_agent_workflow_v1.py','test_local_agent_evidence_v1.py','test_local_agent_chemistry_v1.py','test_solo_product_v1.py','test_web_api.py']
    command=[sys.executable,'-m','pytest','-q',*['tests/'+p for p in tests],'--junitxml='+str(PUBLIC/(identity+'-tests.xml'))]
    began=time.monotonic()
    with (folder/'stdout.log').open('wb') as out,(folder/'stderr.log').open('wb') as err:p=subprocess.run(command,cwd=ROOT,stdout=out,stderr=err,timeout=350)
    result=dict(status='PASS' if p.returncode==0 else 'FAIL',command=command,exit_code=p.returncode,wall_seconds=time.monotonic()-began,stdout=(folder/'stdout.log').read_text(encoding='utf-8',errors='replace'),stderr=(folder/'stderr.log').read_text(encoding='utf-8',errors='replace'),scope='Engineering checks. Unit provider doubles and legacy simulator outputs are not real agent efficacy evidence.')
    write_new(PUBLIC/(identity+'-checks.json'),result);print(json.dumps({k:v for k,v in result.items() if k not in {'stdout','stderr'}}));print(result['stdout'][-2000:]);raise SystemExit(p.returncode)
