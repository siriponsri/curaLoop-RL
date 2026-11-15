"""Same-host fresh-folder/fresh-venv installed-artifact rehearsal, no resolver or model download."""
import importlib.metadata as md,json,os,shutil,subprocess,sys,time,venv
from pathlib import Path
from packaging.requirements import Requirement
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,digest,write_new

def run(command,cwd,env,timeout=90):
    p=subprocess.run(command,cwd=cwd,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=timeout)
    if p.returncode:raise RuntimeError(p.stdout[-1000:]+p.stderr[-2000:])
    return dict(command=[str(x) for x in command],exit_code=p.returncode,stdout=p.stdout[-1200:],stderr=p.stderr[-600:])

if __name__=='__main__':
    target=ACCOUNT/'fresh-folder-v1';target.mkdir(exist_ok=False);receipts=[]
    # Product source only. Research raw datasets, model cache and old accounts never copied.
    for name in ['src','api','configs','examples/solo-product-real','frontend/dist']:
        source=ROOT/name
        if source.exists():shutil.copytree(source,target/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    for name in ['scripts/solo_product.py','Start-Solo-Product.cmd','pyproject.toml','README.md','LICENSE','docs/evidence/hiv-benchmark','docs/evidence/confirmation-study','research/manifests/confirmation_study_release_v1.json']:
        source=ROOT/name
        if source.is_dir():shutil.copytree(source,target/name)
        elif source.is_file():(target/name).parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target/name)
    from curaloop_rd.confirmation_study import INPUTS
    for relative,_,_ in INPUTS.values():
        source=ROOT/relative;output=target/relative;output.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,output)
    site=Path(sys.prefix)/'Lib/site-packages';venv.create(target/'.venv',with_pip=False)
    destination=target/'.venv/Lib/site-packages';destination.mkdir(parents=True,exist_ok=True)
    pending=['fastapi','uvicorn','rdkit','gymnasium','numpy','scikit-learn','pandas'];seen={};files={};total=0
    while pending:
        name=pending.pop();distribution=md.distribution(name);key=distribution.metadata['Name'].lower().replace('_','-')
        if key in seen:continue
        seen[key]=distribution.version
        for raw in distribution.requires or []:
            requirement=Requirement(raw)
            if requirement.marker is None or requirement.marker.evaluate({'extra':''}):pending.append(requirement.name)
        for member in distribution.files or []:
            source=Path(distribution.locate_file(member)).resolve()
            if not source.is_relative_to(site.resolve()) or not source.is_file():continue
            relative=source.relative_to(site.resolve())
            if relative.suffix=='.pyc' or '__pycache__' in relative.parts:continue
            output=destination/relative;output.parent.mkdir(parents=True,exist_ok=True)
            total+=source.stat().st_size
            if total>2*1024**3:raise ValueError('Installed dependency copy exceeds 2 GiB rehearsal bound')
            shutil.copy2(source,output);assert digest(source)==digest(output)
            files[relative.as_posix()]=dict(bytes=output.stat().st_size,sha256=digest(output))
    write_new(ACCOUNT/'rehearsal-installed-files-v1.json',files)
    write_new(target/'installed-runtime-lock.json',dict(method='Offline copy of installed artifacts into new venv; not fresh pip resolution or another OS',distributions=seen,files=len(files),bytes=total))
    python=target/'.venv/Scripts/python.exe';env=dict(os.environ,PYTHONPATH=os.pathsep.join([str(target/'src'),str(target)]),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
    data=target/'owner-data';command=[str(python),str(target/'scripts/solo_product.py')]
    try:
        receipts.append(run(command+['start','--data',str(data),'--port','8767'],target,env))
        receipts.append(run(command+['status','--data',str(data)],target,env))
        from urllib.request import Request,urlopen
        csv_text=(target/'examples/solo-product-real/hiv-50-structures.csv').read_text()
        body=json.dumps(dict(csv_text=csv_text,mode='deterministic',locale='en',require_review=True,parameters=dict(molecular_weight_max=500,logp_max=5,tpsa_max=140))).encode()
        with urlopen(Request('http://127.0.0.1:8767/api/v1/local-workflow/jobs',data=body,headers={'Content-Type':'application/json'})) as response:row=json.loads(response.read())
        def get():
            with urlopen('http://127.0.0.1:8767/api/v1/local-workflow/jobs/'+row['job_id']) as response:return json.loads(response.read())
        for _ in range(120):
            row=get()
            if row['state']=='AWAITING_REVIEW':break
            time.sleep(.1)
        assert row['state']=='AWAITING_REVIEW',row
        time.sleep(.2)
        with urlopen(Request('http://127.0.0.1:8767/api/v1/local-workflow/jobs/'+row['job_id']+'/approve',data=json.dumps({'expected_revision':row['revision']}).encode(),headers={'Content-Type':'application/json'})) as response:response.read()
        for _ in range(120):
            row=get()
            if row['state'] in {'COMPLETED','FAILED'}:break
            time.sleep(.1)
        assert row['state']=='COMPLETED' and row['result']['counts']==dict(input_rows=50,valid=50,rejected=0,selected=30),row
        assert row['provider_calls']==[]
        receipts.append(dict(actual_fresh_folder_workflow='PASS',counts=row['result']['counts'],model_calls=0,job_id=row['job_id']))
        receipts.append(run(command+['backup','--data',str(data),'--archive',str(target/'saved-work.zip')],target,env))
        receipts.append(run(command+['stop','--data',str(data)],target,env))
        restored=target/'restored-data';restored.mkdir()
        receipts.append(run(command+['restore','--archive',str(target/'saved-work.zip'),'--destination',str(restored/'app-local-workflow')],target,env))
        receipts.append(run(command+['start','--data',str(restored),'--port','8767'],target,env))
        with urlopen('http://127.0.0.1:8767/api/v1/local-workflow/jobs/'+row['job_id']) as response:reopened=json.loads(response.read())
        assert reopened['result']==row['result'] and reopened['revision']==row['revision'] and reopened['provider_calls']==[]
        receipts.append(run(command+['status','--data',str(restored)],target,env))
        receipts.append(run(command+['stop','--data',str(restored)],target,env))
        write_new(PUBLIC/'fresh-folder-rehearsal-v1.json',dict(status='PASS_SAME_HOST_FRESH_FOLDER_NEW_VENV_BACKUP_RESTORE',runtime_method='Offline retained installed artifacts; no fresh resolver, new OS or cross-platform claim',distributions=seen,files=len(files),bytes=total,receipts=receipts,model_calls=0,restarted_result_unchanged=True))
        print('PASS same-host fresh-folder/new-venv and backup/restore')
    finally:
        # Stop only launcher sessions created above; never terminate another process.
        for folder in [data,target/'restored-data']:
            if (folder/'launcher.json').exists():
                try:run(command+['stop','--data',str(folder)],target,env,timeout=30)
                except Exception:pass
