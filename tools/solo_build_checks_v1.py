"""Build and check the current UI, retaining every exit and output."""
import json,subprocess,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,PUBLIC,ACCOUNT,write_new
if __name__=='__main__':
    identity=sys.argv[1];results=[]
    folder=ACCOUNT/'checks'/identity;folder.mkdir(parents=True,exist_ok=False)
    for script in ['typecheck','lint','test','build']:
        began=time.monotonic()
        p=subprocess.run(['npm.cmd','run',script],cwd=ROOT/'frontend',capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=180)
        (folder/(script+'.stdout.txt')).write_text(p.stdout,encoding='utf-8');(folder/(script+'.stderr.txt')).write_text(p.stderr,encoding='utf-8')
        results.append(dict(script=script,exit_code=p.returncode,wall_seconds=time.monotonic()-began,tail=(p.stdout+p.stderr)[-2000:]))
    status='PASS' if all(x['exit_code']==0 for x in results) else 'FAIL'
    write_new(PUBLIC/(identity+'-checks.json'),dict(status=status,results=results))
    print(json.dumps(dict(status=status,results=results)));raise SystemExit(0 if status=='PASS' else 1)
