"""Real-source-only product inputs and bounded read-only remote runtime inventory."""
import base64,csv,gzip,hashlib,io,json,subprocess,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,RELEASE,digest,reserve,settle,write_new
REMOTE=r'''
import base64,hashlib,json,os,resource,subprocess,sys
from pathlib import Path
resource.setrlimit(resource.RLIMIT_CPU,(60,60));resource.setrlimit(resource.RLIMIT_AS,(8*1024**3,8*1024**3));os.sched_setaffinity(0,{max(os.sched_getaffinity(0))})
p=json.load(sys.stdin);t=Path('/home/chaw/curaloop-tasks/solo-product-20261115-v1');assert not t.exists() and t.parent.resolve()==t.parent
release=base64.b64decode(p['release']);assert hashlib.sha256(release).hexdigest()==p['release_sha256'];t.mkdir();(t/'release.json').write_bytes(release)
(t/'inventory-source.py').write_bytes(base64.b64decode(p['source']))
def run(args):
 q=subprocess.run(args,capture_output=True,text=True,timeout=20);return dict(exit_code=q.returncode,stdout=q.stdout,stderr=q.stderr)
mp=Path('/data/CIE/cache/ollama/models/manifests/hf.co/scb10x/typhoon2.1-gemma3-12b-gguf/Q4_K_M');md=hashlib.sha256(mp.read_bytes()).hexdigest() if mp.exists() else None
assert md=='ab914ef406c9a78e2a8893eaa3b0ef78049f6c4e2703626433028e838d3a168b','Required retained model manifest unavailable'
out=dict(status='PASS_REMOTE_METADATA_NO_GPU_ALLOCATION',model_manifest_sha256=md,model_manifest=json.loads(mp.read_text()),image=run(['docker','image','inspect','sha256:a61a8fd395dbb931cc8cb1b5da7a2510746575c87113fdc45b647ee59ef7f808','--format','{{json .Config}}']),gpu=run(['nvidia-smi','--query-gpu=index,uuid,name,memory.total,memory.used,utilization.gpu','--format=csv,noheader,nounits']),gpu_processes=run(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,used_gpu_memory','--format=csv,noheader,nounits']),allowed_cores=sorted(os.sched_getaffinity(0)),inference_calls=0,allocated_gpu_seconds=0)
(t/'inventory.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
'''
def csv_text(rows):
 f=io.StringIO(newline='');w=csv.writer(f,lineterminator='\n');w.writerow(['compound_id','smiles']);w.writerows(rows);return f.getvalue()
if __name__=='__main__':
 base=json.loads((PUBLIC/'baseline-software-and-real-source-v1.json').read_text())['source_metadata'];folder=ROOT/'examples/solo-product-real';folder.mkdir();private=ACCOUNT/'real-data';private.mkdir()
 with gzip.open(ROOT/base['hiv']['path'],'rt',encoding='utf-8') as f:source=json.load(f)
 rows=[(r['compound_id'],r['canonical_smiles']) for r in source];assert len(rows)==1200 and len(set(i for i,s in rows))==1200
 for name,selected in [('hiv-1200-structures.csv',rows),('hiv-50-structures.csv',rows[:50])]:
  p=folder/name;p.write_text(csv_text(selected),encoding='utf-8',newline='\n')
 ah=json.loads((ROOT/base['tox21_ahr']['path']).read_text());arows=[(r['candidate_id'],r['canonical_smiles']) for r in ah['records']];assert len(arows)==600
 ap=private/'tox21-ahr-600-structures.csv';ap.write_text(csv_text(arows),encoding='utf-8',newline='\n')
 assert all(set(next(csv.DictReader(io.StringIO(csv_text(r)))).keys())=={'compound_id','smiles'} for r in [rows,arows])
 contract=dict(schema='curaloop.solo.real-source-data.v1',workflow_name='Compound Library QC & Physicochemical Triage',scientific_synthetic_values=False,activity_columns_used=False,source_datasets=base,product_files=[dict(path=p.relative_to(ROOT).as_posix(),sha256=digest(p),rows=n) for p,n in [(folder/'hiv-1200-structures.csv',1200),(folder/'hiv-50-structures.csv',50),(ap,600)]],projection=['compound_id','canonical_smiles -> smiles'],selection='Retained outcome-blind source subsets; HIV50 uses fixed source order prefix, not selected by activity or product outcomes',tox21_distribution='Local QA only; no new commercial/public redistribution clearance claimed',technical_fault_cases='Labelled altered copies of these real CSV inputs only; no invented molecules, assay values or scientific effect')
 write_new(PUBLIC/'real-source-data-contract-v1.json',contract);write_new(folder/'provenance.json',contract|dict(product_files=contract['product_files'][:2],source_datasets=dict(hiv=base['hiv'])))
 (folder/'README.md').write_text('# Real molecular source examples\n\nWorkflow: Compound Library QC & Physicochemical Triage.\n\nThe1200 and50 rows are real structures projected from the retained outcome-blind MoleculeNet HIV replay (NCI DTP AIDS Antiviral Screen). Only compound IDs and canonical SMILES are copied. No activity columns, labels or simulated costs/delays are included. MW/LogP/TPSA are calculated by RDKit when the user runs the workflow; they are not experimental assay measurements.\n\nAttribution: Wu et al., MoleculeNet (2018), DOI10.1039/C7SC02664A; NCI DTP AIDS Antiviral Screen; DeepChem; Therapeutics Data Commons. HIV data licence is stated as CC BY4.0 at https://tdcommons.ai/single_pred_tasks/hts/#hiv . Retain attribution and document the structure-only projection. These subsets are not official leaderboard splits or evidence of antiviral efficacy.\n',encoding='utf-8',newline='\n')
 reserve('remote-runtime-inventory-v1','baseline',120,remote=True,scope='Existing image/model metadata and GPU conflict inventory only; no inference/GPU allocation')
 cmd='python3 -c "import base64;exec(base64.b64decode(\''+base64.b64encode(REMOTE.encode()).decode()+'\'))"'
 q=subprocess.run(['rtk','proxy','ssh','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','100.77.149.83',cmd],input=json.dumps(dict(release=base64.b64encode(RELEASE.read_bytes()).decode(),release_sha256=digest(RELEASE),source=base64.b64encode(REMOTE.encode()).decode())),capture_output=True,text=True,timeout=100)
 write_new(ACCOUNT/'remote-inventory-transport-v1.json',dict(exit_code=q.returncode,stdout=q.stdout,stderr=q.stderr));assert q.returncode==0,q.stderr
 out=json.loads(q.stdout);write_new(PUBLIC/'remote-runtime-inventory-v1.json',out);settle('remote-runtime-inventory-v1',out['status']);print(json.dumps(dict(data_files=contract['product_files'],remote=out)))
