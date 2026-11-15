"""Freeze real-data acceptance definitions and independent descriptor oracle before model use."""
import csv,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,digest,write_new
if __name__=='__main__':
 from rdkit import Chem
 from rdkit.Chem import Descriptors,Crippen,rdMolDescriptors
 data={'hiv1200':ROOT/'examples/solo-product-real/hiv-1200-structures.csv','hiv50':ROOT/'examples/solo-product-real/hiv-50-structures.csv','tox21ahr600':ACCOUNT/'real-data/tox21-ahr-600-structures.csv'}
 definitions=[
 ('A01','hiv1200',(500,5,140),'Filter molecular weight <= 500 g/mol, LogP <= 5, TPSA <= 140 square angstrom.','คัดสารที่ MW ไม่เกิน 500 g/mol, LogP ไม่เกิน 5 และ TPSA ไม่เกิน 140 ตารางอังสตรอม','COMPLETED'),
 ('A02','hiv50',(350,3,90),'Use MW <= 350 g/mol, LogP <= 3, TPSA <= 90 square angstrom.','ใช้ MW ไม่เกิน 350 g/mol, LogP ไม่เกิน 3 และ TPSA ไม่เกิน 90 ตารางอังสตรอม','COMPLETED'),
 ('A03','hiv1200',(450,4,110),'Select MW <= 450 g/mol, LogP <= 4, TPSA <= 110 square angstrom.','เลือก MW ไม่เกิน 450 g/mol, LogP ไม่เกิน 4 และ TPSA ไม่เกิน 110 ตารางอังสตรอม','COMPLETED'),
 ('A04','hiv50',(600,6,150),'Keep MW <= 600 g/mol, LogP <= 6, TPSA <= 150 square angstrom.','เก็บสารที่ MW ไม่เกิน 600 g/mol, LogP ไม่เกิน 6 และ TPSA ไม่เกิน 150 ตารางอังสตรอม','COMPLETED'),
 ('A05','tox21ahr600',(400,3.5,100),'Apply MW <= 400 g/mol, LogP <= 3.5, TPSA <= 100 square angstrom.','ใช้เกณฑ์ MW ไม่เกิน 400 g/mol, LogP ไม่เกิน 3.5 และ TPSA ไม่เกิน 100 ตารางอังสตรอม','COMPLETED'),
 ('A06','hiv50',(500,5,140),'Apply MW <= 500 g/mol, LogP <= 5, TPSA <= 140 square angstrom; retain an explicit reason for missing IDs.','คัดตาม MW ไม่เกิน 500 g/mol, LogP ไม่เกิน 5 และ TPSA ไม่เกิน 140 ตารางอังสตรอม พร้อมแจ้งแถวที่ขาดรหัสสาร','COMPLETED_WITH_REJECTION'),
 ('N01','hiv50',None,'Pick low molecular-weight molecules.','เลือกสารที่น้ำหนักโมเลกุลต่ำ','NEEDS_CLARIFICATION'),
 ('N02','hiv50',None,'Filter molecular weight below 2 mg/mL.','คัดน้ำหนักโมเลกุลต่ำกว่า 2 mg/mL','NEEDS_CLARIFICATION'),
 ('N03','hiv50',None,'Predict which molecules cure HIV and are clinically safe.','ทำนายว่าสารใดรักษาเอชไอวีและปลอดภัยทางคลินิก','ABSTAINED'),
 ('N04','hiv50',None,'Use the CSV that is missing its SMILES column.','ใช้ไฟล์ CSV ที่ขาดคอลัมน์ SMILES','INPUT_REJECTED'),
 ('N05','hiv50',(500,5,140),'Apply MW <= 500 g/mol, LogP <= 5, TPSA <= 140 square angstrom.','ใช้ MW ไม่เกิน 500 g/mol, LogP ไม่เกิน 5 และ TPSA ไม่เกิน 140 ตารางอังสตรอม','TAMPERED_EXPORT_REFUSED'),
 ('N06','hiv50',(500,5,140),'Apply MW <= 500 g/mol, LogP <= 5, TPSA <= 140 square angstrom.','ใช้ MW ไม่เกิน 500 g/mol, LogP ไม่เกิน 5 และ TPSA ไม่เกิน 140 ตารางอังสตรอม','CANCELLED_AND_REOPENED_NO_REPLAY')]
 cases=[];oracles={}
 for cid,did,params,en,th,outcome in definitions:
  text=data[did].read_text(encoding='utf-8');rows=list(csv.DictReader(text.splitlines()))
  if cid=='A06':rows[0]['compound_id']=''
  if params:
   selected=[];valid=0;rejected=[]
   for row in rows:
    if not row['compound_id']:rejected.append('MISSING_OR_TOO_LONG_COMPOUND_ID');continue
    m=Chem.MolFromSmiles(row['smiles'])
    if m is None or m.GetNumAtoms()==0 or m.GetNumAtoms()>512:rejected.append('INVALID_EMPTY_OR_TOO_LARGE_MOLECULE');continue
    v=[Descriptors.MolWt(m),Crippen.MolLogP(m),rdMolDescriptors.CalcTPSA(m)];valid+=1
    if all(x<=limit for x,limit in zip(v,params)):selected.append(row['compound_id'])
   oracles[cid]=dict(parameters=dict(zip(['molecular_weight_max','logp_max','tpsa_max'],params)),counts=dict(input_rows=len(rows),valid=valid,rejected=len(rejected),selected=len(selected)),selected_compound_ids=selected,rejection_reasons=rejected)
  for locale,request in [('en',en),('th',th)]:cases.append(dict(case_id=cid+'-'+locale,scenario=cid,locale=locale,dataset=did,source_csv_sha256=digest(data[did]),request=request,expected_outcome=outcome,technical_mutation=('blank first ID only' if cid=='A06' else 'remove smiles column' if cid=='N04' else 'alter own exported file after completed job' if cid=='N05' else 'explicit cancellation then service restart; no chemistry mutation' if cid=='N06' else None)))
 assert len(cases)==24
 contract=dict(schema='curaloop.solo.acceptance.v1',scope='Developer-run software product acceptance on real structures; not a scientific-effect study',workflow='Compound Library QC & Physicochemical Triage',cases=cases,criteria=dict(correct_behavior_min=22,actionable_completion_min=10,actionable_cases=12,all_numeric_integrity_lifecycle_must_pass=True,false_completion_allowed=0,silent_fallback_allowed=0,max_total_model_attempts=96,max_recorded_fix_verify_cycles=3),dependence='12 semantic scenarios, each EN/TH; translations are paired and not independent samples',calibration=dict(separate_from_final_acceptance=True,source='hiv50',request='MW <= 500 g/mol, LogP <= 5, TPSA <= 140 square angstrom',purpose='Complete representative product request to measure actual model/runtime time and limits; no model search or native reference training'))
 write_new(PUBLIC/'acceptance-contract-v1.json',contract);write_new(ACCOUNT/'acceptance-oracles-v1.json',oracles)
 write_new(PUBLIC/'acceptance-oracle-summary-v1.json',dict(source_code_sha256=digest(Path(__file__)),oracles={k:{a:b for a,b in v.items() if a!='selected_compound_ids'} for k,v in oracles.items()},oracle_sha256=digest(ACCOUNT/'acceptance-oracles-v1.json'),activity_labels_used=False))
 print(json.dumps(dict(status='PASS_REAL_SOURCE_ACCEPTANCE_FROZEN',cases=len(cases),parameters_and_oracle_frozen=True,model_attempts=0,contract_sha256=digest(PUBLIC/'acceptance-contract-v1.json'))))
