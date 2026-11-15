"""Run selected component regressions with actual commands and retained logs."""
import json,subprocess,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,write_new
if __name__=='__main__':
 identity=sys.argv[1];folder=ACCOUNT/'checks'/identity;folder.mkdir(parents=True)
 cmd=[sys.executable,'-m','pytest','-q','tests/test_local_workflow_api_v1.py','tests/test_local_agent_workflow_v1.py','tests/test_local_agent_evidence_v1.py','tests/test_local_agent_chemistry_v1.py','tests/test_solo_product_v1.py','--junitxml='+str(PUBLIC/(identity+'-tests.xml'))]
 began=time.monotonic()
 with (folder/'stdout.log').open('wb') as o,(folder/'stderr.log').open('wb') as e:p=subprocess.run(cmd,cwd=ROOT,stdout=o,stderr=e,timeout=300)
 result=dict(status='PASS' if p.returncode==0 else 'FAIL',command=cmd,exit_code=p.returncode,wall_seconds=time.monotonic()-began,stdout=(folder/'stdout.log').read_text(encoding='utf-8',errors='replace'),stderr=(folder/'stderr.log').read_text(encoding='utf-8',errors='replace'),scope='Engineering tests; provider doubles are not real model evidence')
 write_new(PUBLIC/(identity+'-checks.json'),result);print(json.dumps(result));assert p.returncode==0
