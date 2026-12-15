#!/usr/bin/env python3
"""Offline design-package checks. Does not import either project or contact services.

This checks the included fixture contracts and selected boundary failures. It is
not a production bridge, scientific oracle, native PTP validator or experiment.
"""
from pathlib import Path, PurePosixPath, PureWindowsPath
from copy import deepcopy
import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
try:
    from jsonschema import Draft202012Validator
except ImportError:
    raise SystemExit('Missing local dependency: jsonschema >=4.21,<5. No installation was attempted.')

ROOT=Path(__file__).resolve().parents[1]

def load(path):
    return json.loads(path.read_text(encoding='utf-8'))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def fixture_schema(name):
    return 'capability_descriptor' if name.startswith('capability_') else Path(name).stem

def checked_path(relative):
    require(isinstance(relative,str) and bool(relative),'empty artifact path')
    p=PurePosixPath(relative)
    require(not p.is_absolute() and not PureWindowsPath(relative).is_absolute(),'absolute artifact path')
    require('..' not in p.parts and '\\' not in relative and ':' not in relative,'unsafe artifact path')
    current=ROOT
    for part in p.parts:
        current=current/part
        require(not current.is_symlink(),'symlink artifact path')
    require(current.resolve().is_relative_to(ROOT),'artifact path escapes package')
    require(current.is_file(),'artifact is not an existing regular file')
    return current

def validate_fixtures(fixtures, schemas):
    for name,value in fixtures.items():
        Draft202012Validator(schemas[fixture_schema(name)]).validate(value)
        require(value['illustrative'] is True,'package example not marked illustrative')
    ids=[v['id'] for v in fixtures.values()]
    require(len(ids)==len(set(ids)),'duplicate fixture id')
    lookup={v['id']:v for v in fixtures.values()}
    a=fixtures['artifact_ref.json']; p=fixtures['patent_projection.json']
    e=fixtures['evidence_item.json']; h=fixtures['handoff_manifest.json']
    b=fixtures['budget_envelope.json']; t=fixtures['task_request.json']
    w=fixtures['workflow_plan.json']; r=fixtures['run_receipt.json']; link=fixtures['entity_link.json']

    file=checked_path(a['relative_path']); raw=file.read_bytes()
    require(a['hash']['scheme']=='file_bytes','artifact digest must name file_bytes')
    require(hashlib.sha256(raw).hexdigest()==a['hash']['digest'],'artifact digest mismatch')
    require(len(raw)==a['size_bytes'],'artifact size mismatch')
    require(p['received_artifact_id']==a['id'],'projection artifact unresolved')
    require(p['received_artifact_digest']==a['hash'],'projection received digest differs')
    require(e['artifact_id']==a['id'] and e['id'] in p['evidence_ids'],'evidence reference unresolved')
    require(e['source_id']==p['source_id'],'source reference mismatch')
    require(h['projection_id']==p['id'] and h['artifact_ids']==[a['id']],'handoff reference mismatch')
    require(h['source_commit']==p['producer']['commit'],'producer commit mismatch')
    require(h['recipient_id']==p['recipient_id']==t['actor_id'],'recipient mismatch')
    purpose=h['purpose']
    require(purpose==p['export_purpose']==t['purpose'],'purpose mismatch')
    require(purpose in p['rights']['permitted_purposes'] and purpose in e['permitted_purposes'],'purpose not permitted')
    for value in [a,p,e,t]:
        role=value['exposure_role']
        require(role not in ['protected','unknown'],'protected or unknown exposure role')
        require(role in h['allowed_exposure_roles'],'exposure role not allowed')
    payload=json.loads(raw)
    allowed=set(p['rights']['allowed_payload_fields']) & set(h['payload_field_allowlist'])
    require(set(payload)<=allowed,'payload contains a field outside the projection allowlist')
    require(e['locator']['kind']=='json_pointer','example locator kind unexpected')
    pointer=e['locator']['value']
    require(pointer.startswith('/') and '/' not in pointer[1:],'unsupported example pointer')
    require(payload.get(pointer[1:])==e['statement'],'evidence statement does not match the transmitted field')
    require(p['validation_scope']=='source_integrity_only','source integrity scope promoted')
    require(p['scientific_validation']=='not_performed' and e['scientific_validation']=='not_performed','scientific validation needs a separate independent evaluation contract')
    require(p['legal_assessment']=='not_performed' and e['legal_assessment']=='not_performed','legal assessment promoted')
    if not p['original_payload_available_to_consumer']:
        require(p['source_digest_verification']!='rechecked_from_permitted_original','original digest recheck claimed without original payload')
        require(p['producer']['original_verification']!='rechecked_from_permitted_original','producer/source recheck conflated')
        require(e['bridge_check']!='permitted_original_checked','evidence claims original check without permitted original')
    require(p['source_provenance']['source_id']==e['source_id'],'source provenance identity mismatch')
    original=e['producer_evidence']
    require(original['payload_hash']==p['producer_source_digest']['digest'],'original evidence payload hash lost')
    if original['evidence_kind'] in ['system_inference','unresolved']:
        require(original['verification_status']=='not_independently_validated','original inference promoted to checked fact')
    if original['extraction_method']=='authored_inference':
        require(original['evidence_kind'] in ['system_inference','unresolved'],'authored inference mapped to source fact')
    for field in ['statement','support_basis']:
        require(original[field] is not None or field in original['omitted_fields'],'missing original field has no omission record')
    for candidate in p['producer_candidates']:
        if candidate['association_kind']=='disclosed_link' and candidate['support_in_projection']=='present':
            require(bool(candidate['disclosure_evidence_ids']),'disclosed link without supporting evidence')
    require(p['producer_schema_compatibility']=='not_native_roundtrip','filtered projection mislabeled as native')
    require(p['producer_source_digest']['scheme']=='ptp_canonical_json_payload_v1','original hash scheme lost')
    require(p['producer_source_digest']['digest']!=p['received_artifact_digest']['digest'],'fixture source/projection hash conflated')
    require(set(e['omissions'])<=set(p['omissions']),'omissions lost between evidence and projection')
    require(not p['omissions'] or p['completeness']=='partial_with_omissions','omissions hidden by completion claim')
    if link['source_form'] in ['markush','text_mention','stereochemistry_unspecified']:
        require(link['relation']!='exact_identity','ambiguous form promoted to exact identity')
    require(set(link['evidence_ids'])<=set(lookup),'entity-link evidence unresolved')

    require(t['budget_id']==w['budget_id']==r['budget_id']==b['id'],'budget reference mismatch')
    require(w['task_id']==r['task_id']==t['id'] and r['plan_id']==w['id'],'task/plan reference mismatch')
    require(set(t['input_artifact_ids'])=={a['id']},'task artifact unresolved')
    steps={s['step_id']:s for s in w['steps']}
    require(len(steps)==len(w['steps']),'duplicate workflow step')
    colors={}
    def visit(step):
        require(step in steps,'unresolved workflow dependency')
        require(colors.get(step)!=1,'cyclic workflow dependency')
        if colors.get(step)==2:return
        colors[step]=1
        for prior in steps[step]['depends_on']:visit(prior)
        colors[step]=2
    for sid,s in steps.items():
        visit(sid)
        require(s['capability_id'] in lookup,'unresolved capability')
        c=lookup[s['capability_id']]
        require(c.get('enabled') is False and c.get('status')=='PROPOSED','fixture capability unexpectedly active')
        require(set(s['input_artifact_ids'])<={a['id']},'workflow artifact unresolved')
    if b['status']!='ACTIVE' or not b['execution_authorized']:
        require(not t['execution_requested'] and not r['execution_requested'],'execution requested without active authority')
        require(r['state']=='NOT_RUN' and not r['attempts'],'attempts under proposed budget')
    if r['state']=='NOT_RUN':
        require(r['cost']['status']=='not_attempted','not-run cost status incorrect')
        require(all(r['cost'][k]==0 for k in ['charged_interactions','cpu_seconds','allocated_gpu_seconds','paid_cost']),'not-run receipt has fabricated cost')
    if r['state']=='UNKNOWN_AFTER_DISPATCH' or any(x['state']=='unknown_after_dispatch' for x in r['attempts']):
        require(r['cost']['status']=='unknown','unknown attempt cost represented as measured')
    require(not h['execution_authorized'],'handoff grants execution')
    return True

def check_research():
    d=load(ROOT/'config/research_design.json')
    c=d['cohort']; counts=c['proposed_dependency_groups']
    require(sum(counts[k] for k in ['training','development','final'])==counts['total']==96,'cohort sum')
    require(counts['total']*c['dossiers_per_group']==c['nominal_dossiers']==384,'dossier count')
    m=d['model_calls']; require(sum(m[k]['maximum'] for k in ['final_llm','calibration_llm','live_product','engineering_reserve'])==m['total_maximum']==1440,'model call ledger')
    require(m['final_llm']['maximum']==32*2*3*6 and m['calibration_llm']['maximum']==8*2*6,'model formula')
    op=d['operation_ledger']; subtotal=sum(x['maximum'] for x in op['entries'])
    require(subtotal==op['explicit_subtotal']==1579600,'operation subtotal')
    require(subtotal+op['unallocated_remainder']==op['total_cap']==1600000,'operation ceiling')
    require(sum(x['cpu_core_hours'] for x in d['phase_caps'])==d['resource_caps']['aggregate_cpu_core_hours']==240,'CPU cap sum')
    require(sum(x['gpu_device_hours'] for x in d['phase_caps'])==d['resource_caps']['allocated_gpu_device_hours']==48,'GPU cap sum')
    require(sum(d['disk_allocation_GiB'].values())==d['resource_caps']['additional_disk_GiB']==32,'disk cap sum')
    require(d['budget']['llm_baseline_secondary_budgets_status']=='NOT_PLANNED','unfunded LLM secondary arm')
    require(d['results']['status']=='NOT_RUN' and d['results']['primary_effect'] is None,'invented experiment outcome')
    for k,v in d['authorization'].items():
        require(v is (k in ['planning_documents','static_schema_fixture_validation']),'unexpected research authorization '+k)
    a=load(ROOT/'config/authorization.json')
    require(a['status']=='DESIGN_ONLY','package authority changed')
    for k,v in a.items():
        if k not in ['status','planning_and_static_package_checks']:require(v is False,'execution authority '+k)
    policy=load(ROOT/'config/patent_bridge_policy.template.json')
    require(not policy['enabled'] and policy['deny_if_any_limit_unset'],'unsafe live bridge template')
    require(not any([policy['allow_live_search'],policy['allow_job_submission'],policy['allow_resume'],policy['allow_protected_data']]),'template grants new work')

def run():
    schemas={p.name.replace('.schema.json',''):load(p) for p in (ROOT/'schemas').glob('*.schema.json')}
    require(len(schemas)==10,'expected ten contracts')
    for schema in schemas.values():Draft202012Validator.check_schema(schema)
    fixtures={p.name:load(p) for p in (ROOT/'examples').glob('*.json')}
    validate_fixtures(fixtures,schemas); check_research()
    cases=[]
    def negative(name, mutator):
        changed=deepcopy(fixtures); mutator(changed)
        try:validate_fixtures(changed,schemas)
        except Exception as exc:cases.append({'name':name,'status':'REJECTED_AS_EXPECTED','reason':str(exc).splitlines()[0][:180]})
        else:raise AssertionError('Negative case accepted: '+name)
    negative('artifact hash mismatch',lambda d:d['artifact_ref.json']['hash'].update(digest='0'*64))
    negative('relative path traversal',lambda d:d['artifact_ref.json'].update(relative_path='../outside.json'))
    negative('absolute Windows path',lambda d:d['artifact_ref.json'].update(relative_path='C:\\private\\file.json'))
    negative('unknown contract version',lambda d:d['task_request.json'].update(contract_version='99.0'))
    negative('workflow cycle',lambda d:d['workflow_plan.json']['steps'][0]['depends_on'].append('demo:step4'))
    negative('unresolved dependency',lambda d:d['workflow_plan.json']['steps'][0]['depends_on'].append('demo:missing'))
    negative('wrong intended purpose',lambda d:d['handoff_manifest.json'].update(purpose='redistribution'))
    negative('unapproved transmitted field',lambda d:d['handoff_manifest.json']['payload_field_allowlist'].remove('value'))
    negative('protected material role',lambda d:d['artifact_ref.json'].update(exposure_role='protected'))
    negative('original source check without source',lambda d:d['patent_projection.json'].update(source_digest_verification='rechecked_from_permitted_original'))
    negative('evidence original check without source',lambda d:d['evidence_item.json'].update(bridge_check='permitted_original_checked'))
    negative('producer inference promoted to fact',lambda d:d['evidence_item.json']['producer_evidence'].update(evidence_kind='unresolved',verification_status='field_value_checked'))
    negative('missing original field without omission',lambda d:d['evidence_item.json']['producer_evidence'].update(support_basis=None))
    negative('native/projected artifact confusion',lambda d:d['patent_projection.json'].update(producer_schema_compatibility='native_validator_separately_verified'))
    negative('source integrity promoted to science',lambda d:d['patent_projection.json'].update(scientific_validation='separately_evaluated'))
    negative('invented exact Markush link',lambda d:d['entity_link.json'].update(source_form='markush',relation='exact_identity'))
    negative('proposed budget starts execution',lambda d:d['task_request.json'].update(execution_requested=True))
    negative('unsupported evidence text',lambda d:d['evidence_item.json'].update(statement='Fabricated result not in the exported field.'))
    negative('negative resource budget',lambda d:d['budget_envelope.json'].update(interaction_cap=-1))
    sym=ROOT/'examples/artifacts/.validation_symlink'
    try:
        sym.symlink_to(ROOT/'examples/artifacts/patent_projection_payload.json')
        negative('symlink artifact',lambda d:d['artifact_ref.json'].update(relative_path='examples/artifacts/.validation_symlink'))
    except (OSError,NotImplementedError) as exc:
        cases.append({'name':'symlink artifact','status':'SKIPPED_PLATFORM','reason':str(exc)})
    finally:
        if sym.is_symlink():sym.unlink()
    report={'checked_at_utc':datetime.now(timezone.utc).isoformat(),'scope':'Offline design schemas, illustrative fixture invariants, arithmetic and authorization flags only','status':'PASS','schema_count':len(schemas),'illustrative_fixture_count':len(fixtures),'negative_cases':cases,'research_ledger_arithmetic':'PASS','execution_authorization_remains':False,'scientific_or_integration_result':'NOT_RUN','limits':['No native PTP round-trip check','No real service/MCP/authentication run','No scientific oracle or data eligibility validation','No browser GUI acceptance','No performance measurement','No exhaustive security verification']}
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--write-report',action='store_true'); args=parser.parse_args()
    try:report=run()
    except Exception as exc:
        print(json.dumps({'status':'FAIL','error':str(exc)},ensure_ascii=False,indent=2));sys.exit(1)
    if args.write_report:
        (ROOT/'audit/package_validation.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2,ensure_ascii=False))
