"""Full return/reread of the inventory root and fresh absence of all owned model sessions."""
import base64,hashlib,json,subprocess,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,reserve,settle,write_new,digest
from curaloop_rd.solo_runtime_v1.client import RuntimeManager
REMOTE=r'''
import base64,hashlib,json,os,resource,shutil,sys
from pathlib import Path
resource.setrlimit(resource.RLIMIT_CPU,(30,30));resource.setrlimit(resource.RLIMIT_AS,(8*1024**3,8*1024**3));os.sched_setaffinity(0,{max(os.sched_getaffinity(0))})
p=json.load(sys.stdin);t=Path('/home/chaw/curaloop-tasks/solo-product-20261115-v1')
assert t.resolve()==t and t.parent.resolve()==Path('/home/chaw/curaloop-tasks') and not t.is_symlink()
if p['action']=='absence':assert not t.exists();print(json.dumps(dict(status='PASS_FRESH_INVENTORY_ROOT_ABSENCE')));sys.exit()
files={};payload={};size=0
for q in t.rglob('*'):
 assert not q.is_symlink()
 if q.is_file():
  b=q.read_bytes();size+=len(b);assert size<=16*1024**2
  n=q.relative_to(t).as_posix();files[n]=dict(bytes=len(b),sha256=hashlib.sha256(b).hexdigest());payload[n]=base64.b64encode(b).decode()
if p['action']=='return':print(json.dumps(dict(files=files,payload=payload)))
else:
 assert p['action']=='cleanup' and files==p['verified_manifest']
 assert t.name=='solo-product-20261115-v1' and t.parent==Path('/home/chaw/curaloop-tasks')
 shutil.rmtree(t);assert not t.exists();print(json.dumps(dict(status='PASS_REMOTE_INDEPENDENT_REREAD_AND_EXACT_CLEANUP',files=len(files))))
'''
if __name__=='__main__':
    reserve('remote-final-return-v2','delivery',1200,remote=True,scope='No GPU/inference; verify all session absences and return/reread/exact-clean inventory root')
    manager=RuntimeManager(ACCOUNT/'product-runtime',lifetime_limit=96);sessions=[];folder=ACCOUNT/'remote-inventory-return-v2';folder.mkdir(exist_ok=False)
    def remote(payload):
        command='python3 -c "import base64;exec(base64.b64decode(\''+base64.b64encode(REMOTE.encode()).decode()+'\'))"'
        p=subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','100.77.149.83',command],input=json.dumps(payload),capture_output=True,text=True,timeout=80)
        write_new(folder/(payload['action']+'-transport.json'),dict(exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr));assert p.returncode==0,p.stderr
        return json.loads(p.stdout)
    status='FAIL'
    try:
        for row in manager.status()['sessions']:
            assert row['state']=='CLOSED'
            saved=manager.read(row['session_id']);proof=manager.root/row['session_id']/'verified-return.json'
            if proof.is_file():manifest=json.loads(proof.read_text())['files']
            else:
                proof=proof.parent/'return-manifest.json';assert proof.is_file()
                manifest=json.loads(proof.read_text())
                assert saved.get('cleanup') and saved.get('absence'), 'Legacy closed session requires original cleanup/absence receipts'
            for name,identity in manifest.items():
                p=proof.parent/'returned'/name;assert p.stat().st_size==identity['bytes'] and digest(p)==identity['sha256']
            absence=manager._remote(saved,'absence');sessions.append(dict(session_id=row['session_id'],returned_files=len(manifest),local_reread=True,fresh_remote_absence=absence))
        exported=remote({'action':'return'})
        for name,identity in exported['files'].items():
            assert name in {'release.json','inventory-source.py','inventory.json'}
            data=base64.b64decode(exported['payload'][name],validate=True);assert len(data)==identity['bytes'] and hashlib.sha256(data).hexdigest()==identity['sha256']
            p=folder/name
            with p.open('xb') as out:out.write(data)
            assert digest(p)==identity['sha256']
        write_new(folder/'manifest.json',exported['files'])
        cleanup=remote({'action':'cleanup','verified_manifest':exported['files']});absence=remote({'action':'absence'})
        status='PASS_ALL_PRODUCT_REMOTE_RETURN_REREAD_AND_FRESH_ABSENCE'
        write_new(PUBLIC/'remote-closeout-v1.json',dict(status=status,sessions=sessions,inventory_root_files=len(exported['files']),inventory_cleanup=cleanup,inventory_absence=absence,models_and_shared_cache_retained=True,other_projects_not_targeted=True,new_model_calls=0))
    finally:settle('remote-final-return-v2',status)
    print(status)
