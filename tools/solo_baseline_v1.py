"""Bounded baseline and structure-only source projection metadata, no activity output."""
import gzip,hashlib,json,subprocess,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,write_new,digest
if __name__=='__main__':
 import rdkit,fastapi,pydantic,pytest
 outcomes=[]
 commands=[['node','--version'],['npm.cmd','--version'],[sys.executable,'-m','pytest','-q','tests/test_local_workflow_api_v1.py','tests/test_local_agent_workflow_v1.py','tests/test_local_agent_evidence_v1.py','tests/test_local_agent_chemistry_v1.py','--junitxml='+str(PUBLIC/'baseline-tests.xml')]]
 folder=ACCOUNT/'baseline';folder.mkdir()
 for i,command in enumerate(commands):
  began=time.monotonic()
  with (folder/(str(i)+'-stdout.log')).open('wb') as o,(folder/(str(i)+'-stderr.log')).open('wb') as e:p=subprocess.run(command,cwd=ROOT,stdout=o,stderr=e,timeout=300)
  outcomes.append(dict(command=command,exit_code=p.returncode,wall_seconds=time.monotonic()-began,stdout_tail=(folder/(str(i)+'-stdout.log')).read_text(errors='replace')[-1200:]))
 hm=ROOT/'src/curaloop/resources/hiv_manifest.json';manifest=json.loads(hm.read_text());hp=ROOT/'src/curaloop/resources/hiv_replay_v1.json.gz';assert digest(hp)==manifest['resource_sha256']
 with gzip.open(hp,'rt',encoding='utf-8') as f:d=json.load(f)
 def shape(d):
  if isinstance(d,list):return dict(type='list',rows=len(d),row_fields=list(d[0]) if d and isinstance(d[0],dict) else None)
  return dict(type='dict',fields=list(d),containers={k:dict(type=type(v).__name__,length=len(v),row_fields=list(v[0]) if isinstance(v,list) and v and isinstance(v[0],dict) else None) for k,v in d.items() if isinstance(v,(list,dict))})
 registry=json.loads((ROOT/'research/manifests/ncats_development_tasks_v1.json').read_text());ahp=ROOT/registry['local_resource_files']['ncats2014-ahr-development-v1'];expected=registry['records'][0]['dataset_sha256'];assert digest(ahp)==expected
 ah=json.loads(ahp.read_text())
 sources=dict(hiv=dict(path=hp.relative_to(ROOT).as_posix(),sha256=digest(hp),shape=shape(d),paper='10.1039/C7SC02664A',source='MoleculeNet / NCI DTP AIDS Antiviral Screen',source_rows=manifest['source_rows'],selected_rows=manifest['subset_rows']),tox21_ahr=dict(path=ahp.relative_to(ROOT).as_posix(),sha256=digest(ahp),shape=shape(ah),paper='10.3389/fenvs.2015.00085',source='NCATS Tox21 Challenge 2014 AhR / PubChem AID743122',rights='Existing local-use review; not automatically cleared for public redistribution'))
 write_new(PUBLIC/'baseline-software-and-real-source-v1.json',dict(status='BASELINE_CAPTURED',versions=dict(python=sys.version,rdkit=rdkit.__version__,fastapi=fastapi.__version__,pydantic=pydantic.__version__),checks=outcomes,source_metadata=sources,activity_values_printed_or_projected=False,model_calls=0))
 print(json.dumps(dict(versions=dict(rdkit=rdkit.__version__),checks=outcomes,sources=sources)))
