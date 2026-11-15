"""One real retained-model plan plus actual RDKit/report; stop/return/reread/cleanup."""
import json,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,authority,digest,reserve,settle,save,write_new
from curaloop_rd.solo_runtime_v1.client import RuntimeManager
from curaloop_rd.local_agent_v1.store import JobStore
from curaloop_rd.local_agent_v1.engine import LocalWorkflowEngine
if __name__=='__main__':
 r,l=authority('baseline');assert (PUBLIC/'acceptance-contract-v1.json').exists()
 if not l['attempts']['fix_verify_cycles']:l['attempts']['fix_verify_cycles'].append(dict(cycle=1,stage='baseline',status='IN_PROGRESS',scope='Decouple product runtime and prove bounded lifecycle; one pre-dispatch generated-shell quoting error caught by compile was corrected before any runtime session'));save(l)
 reserve('remote-calibration-runtime-v1','baseline',900,gpu=300,remote=True,scope='One bounded dedicated retained-model session; one real plan, actual descriptors, complete per-session return and exact cleanup')
 manager=RuntimeManager(ACCOUNT/'product-runtime',lifetime_limit=96);result={};sid=None;began=time.monotonic()
 try:
  status=manager.start(seconds=300,cpu_seconds=600,max_calls=4);sid=status['sessions'][0]['session_id']
  callid='solo-calibration-plan-v1';l=json.loads((ACCOUNT/'ledger.json').read_text());l['attempts']['model'].append(dict(call_id=callid,stage='baseline',purpose='calibration',status='ATTEMPT_STARTED'));save(l)
  schema={'type':'object','properties':{'action':{'const':'compute'},'parameters':{'type':'object','properties':{k:{'type':'number'} for k in ['molecular_weight_max','logp_max','tpsa_max']},'required':['molecular_weight_max','logp_max','tpsa_max'],'additionalProperties':False}},'required':['action','parameters'],'additionalProperties':False}
  response=manager.generate(callid,[{'role':'system','content':'Return the exact numeric physicochemical filtering limits from the user request as JSON. MW is g/mol, LogP dimensionless, TPSA square angstrom. No other claims.'},{'role':'user','content':'MW <= 500 g/mol, LogP <= 5, TPSA <= 140 square angstrom'}],schema=schema,max_tokens=256)
  write_new(ACCOUNT/'calibration-response-v1.json',response);plan=json.loads(response['raw']);assert plan=={'action':'compute','parameters':{'molecular_weight_max':500,'logp_max':5,'tpsa_max':140}},plan
  l=json.loads((ACCOUNT/'ledger.json').read_text());l['attempts']['model'][-1]['status']='PASS_REAL_RESPONSE';save(l)
  store=JobStore(ACCOUNT/'calibration-workflow');job=store.create(dict(csv_text=(ROOT/'examples/solo-product-real/hiv-50-structures.csv').read_text(),goal='Actual model-selected limits on real MoleculeNet HIV structures',parameters=plan['parameters'],mode='deterministic',locale='en'))
  completed=LocalWorkflowEngine(store).run(job['job_id']);assert completed['state']=='COMPLETED',completed.get('error')
  result=dict(status='PASS_REAL_MODEL_PLAN_AND_RDKIT_REPORT',session_id=sid,model=response['model'],model_digest=response['model_digest'],plan=plan,tokens=response['tokens'],prompt_tokens=response['prompt_tokens'],model_wall_seconds=response['wall_seconds'],workflow=dict(job_id=job['job_id'],state=completed['state'],counts=completed['result']['counts'],tool_cpu_seconds=completed['result']['tool_cpu_seconds'],tool_wall_seconds=completed['result']['tool_wall_seconds']),model_attempts=1,real_source='MoleculeNet HIV structure projection50',scientific_effect_claim=False)
 except BaseException as e:
  result=dict(status='FAIL_RUNTIME_CALIBRATION',error_type=type(e).__name__,error=str(e));raise
 finally:
  status=manager.status();pending=[x for x in status['sessions'] if x['state']!='CLOSED']
  for row in pending:
   sid=row['session_id']
   try:result['stop_and_return']=manager.stop(sid)
   except BaseException as e:result['stop_and_return_error']=type(e).__name__+': '+str(e)
  result['total_wall_seconds']=time.monotonic()-began;write_new(PUBLIC/'runtime-calibration-v1.json',result)
  settle('remote-calibration-runtime-v1',result['status'],model_sessions_created=len(status['sessions']))
  print(json.dumps(result))
