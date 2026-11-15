"""Final source/built-UI release plus retained installed runtime; same-host acceptance."""
import json,os,shutil,subprocess,sys,time,urllib.request
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,digest,write_new
if __name__=='__main__':
    target=ACCOUNT/'release-v1';target.mkdir(exist_ok=False)
    for name in ['src','api','configs','examples/solo-product-real','frontend/dist','docs/05_product/metadata-workspace-v2','docs/evidence/hiv-benchmark']:
        source=ROOT/name
        if source.is_dir():shutil.copytree(source,target/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    names=['scripts/solo_product.py','Start-Solo-Product.cmd','Stop-Solo-Product.cmd','pyproject.toml','requirements-solo-product-lock.txt','README.md','LICENSE','THIRD_PARTY_NOTICES.md','docs/08_agent_rd/SOLO_PRODUCT_QUICKSTART_EN_TH.md']
    from curaloop_rd.confirmation_study import INPUTS
    names.extend(relative for relative,_,_ in INPUTS.values())
    for name in names:
        source=ROOT/name;out=target/name
        if source.is_file():out.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,out)
    shutil.copytree(ACCOUNT/'fresh-folder-v1/.venv',target/'.venv',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    files=json.loads((ACCOUNT/'rehearsal-installed-files-v1.json').read_text())
    for name,meta in files.items():
        p=target/'.venv/Lib/site-packages'/name
        assert p.stat().st_size==meta['bytes'] and digest(p)==meta['sha256']
    python=target/'.venv/Scripts/python.exe';command=[str(python),str(target/'scripts/solo_product.py')];data=target/'.local/solo-owner'
    env=dict(os.environ,PYTHONPATH=os.pathsep.join([str(target/'src'),str(target)]),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
    env.pop('CURALOOP_PRODUCT_RUNTIME_PATH',None);env.pop('CURALOOP_PRODUCT_MODEL_ATTEMPT_LIMIT',None)
    receipts=[]
    def run(args):
        p=subprocess.run(command+args,cwd=target,env=env,capture_output=True,text=True,encoding='utf-8',timeout=60)
        receipts.append(dict(args=args,exit_code=p.returncode,stdout=p.stdout[-1400:],stderr=p.stderr[-1600:]));assert p.returncode==0,receipts[-1]
    def api(path,body=None):
        req=urllib.request.Request('http://127.0.0.1:8767'+path,data=None if body is None else json.dumps(body).encode(),headers={'Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=30) as r:return json.loads(r.read())
    try:
        run(['start','--data',str(data),'--port','8767']);run(['status','--data',str(data)])
        for path in ['/workflow','/','/lab','/benchmarks','/compounds','/scenario','/evidence','/confirmation','/agent','/presentation','/archive/c-workspace/workspace.html','/api/v1/studies/cf1','/api/v1/evidence']:
            with urllib.request.urlopen('http://127.0.0.1:8767'+path,timeout=30) as r:assert r.status==200
        row=api('/api/v1/local-workflow/jobs',dict(csv_text=(target/'examples/solo-product-real/hiv-1200-structures.csv').read_text(),mode='deterministic',require_review=True))
        for _ in range(200):
            row=api('/api/v1/local-workflow/jobs/'+row['job_id'])
            if row['state']=='AWAITING_REVIEW':break
            time.sleep(.1)
        assert row['state']=='AWAITING_REVIEW';time.sleep(.2)
        api('/api/v1/local-workflow/jobs/'+row['job_id']+'/approve',{'expected_revision':row['revision']})
        for _ in range(200):
            row=api('/api/v1/local-workflow/jobs/'+row['job_id'])
            if row['state'] in {'COMPLETED','FAILED'}:break
            time.sleep(.1)
        assert row['state']=='COMPLETED' and row['result']['counts']==dict(input_rows=1200,valid=1200,rejected=0,selected=873),row
        assert not row['provider_calls'];run(['stop','--data',str(data)])
        run(['start','--data',str(data),'--port','8767'])
        again=api('/api/v1/local-workflow/jobs/'+row['job_id']);assert again['result']==row['result'] and again['revision']==row['revision']
        assert api('/api/v1/solo-product/runtime')['total_attempts']==0;run(['stop','--data',str(data)])
        inventory={p.relative_to(target).as_posix():dict(bytes=p.stat().st_size,sha256=digest(p)) for base in ['src','api','frontend/dist','scripts','examples/solo-product-real'] for p in (target/base).rglob('*') if p.is_file() and '__pycache__' not in p.parts}
        write_new(ACCOUNT/'release-source-inventory-v1.json',inventory)
        write_new(PUBLIC/'final-release-rehearsal-v1.json',dict(status='PASS_FINAL_SOURCE_UI_SAME_HOST_RUNTIME_AND_RESTART',release=str(target),installed_files_verified=len(files),source_inventory_sha256=digest(ACCOUNT/'release-source-inventory-v1.json'),receipts=receipts,all_ten_routes_and_c_workspace_http200=True,authenticated_cf1_aggregates_http200=True,actual_rdkit_counts=row['result']['counts'],model_calls=0,unsupported_claims=['fresh online resolution','fresh OS','cross-platform','live external connectors','independent user validation']))
        print('PASS final release same-host startup, real RDKit, archive routes and restart')
    finally:
        try:run(['stop','--data',str(data)])
        except Exception:pass
