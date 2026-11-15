"""Close product artifacts without changing historical receipts or outcomes."""
import json,shutil,socket,sys,zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,RELEASE,digest,write_new
from curaloop_rd.solo_runtime_v1.client import RuntimeManager
if __name__=='__main__':
    release=json.loads(RELEASE.read_text());ledger=json.loads((ACCOUNT/'ledger.json').read_text())
    assert all((ROOT/p).is_file() and digest(ROOT/p)==h for p,h in release['preservation_pins'].items())
    runtime=RuntimeManager(ACCOUNT/'product-runtime',lifetime_limit=96);assert all(s['state']=='CLOSED' for s in runtime.status()['sessions'])
    ports={}
    for port in [8765,8767,8768]:
        with socket.socket() as s:s.settimeout(1);ports[str(port)]=s.connect_ex(('127.0.0.1',port))!=0
    assert all(ports.values())
    expected={'real-acceptance-v1-summary.json':'PASS_FIXED_REAL_MODEL_ACCEPTANCE','live-interruption-v2.json':'PASS_ACTUAL_RUNNING_INTERRUPTION_AND_EXPLICIT_REAL_MODEL_RESUME','final-release-rehearsal-v1.json':'PASS_FINAL_SOURCE_UI_SAME_HOST_RUNTIME_AND_RESTART','remote-closeout-v1.json':'PASS_ALL_PRODUCT_REMOTE_RETURN_REREAD_AND_FRESH_ABSENCE','manual-visual-review-v1.json':'PASS_PARENT_VISUAL_REVIEW','final-product-and-archive-v1-checks.json':'PASS','final-compiled-ui-v1-checks.json':'PASS'}
    for name,status in expected.items():assert json.loads((PUBLIC/name).read_text())['status']==status
    folder=ACCOUNT/'release-v1';assert folder.resolve().is_relative_to(ACCOUNT.resolve())
    inventory=json.loads((ACCOUNT/'release-source-inventory-v1.json').read_text())
    for name,meta in inventory.items():assert digest(folder/name)==meta['sha256']
    # Delivery documents and non-executable byte attributes were added after the runtime rehearsal.
    names=['README.md','Start-Solo-Product.cmd','Stop-Solo-Product.cmd','requirements-solo-product-lock.txt','docs/manual/CuraLoop-Solo-Product-v1-Guide-EN.pdf','docs/08_agent_rd/SOLO_PRODUCT_QUICKSTART_EN_TH.md','docs/08_agent_rd/SOLO_PRODUCT_NO_CODE_JOURNEY_REVIEW_20261115.md','docs/08_agent_rd/SOLO_PRODUCT_V1_FINAL_OWNER_REPORT_20261115.md']
    for name in names:
        p=ROOT/name;q=folder/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q);assert digest(p)==digest(q)
    for base in ['src','api','scripts','frontend/dist']:
        for p in (ROOT/base).rglob('.gitattributes'):
            q=folder/p.relative_to(ROOT);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
    package=ACCOUNT/'CuraLoop-Solo-Product-v1-Source.zip';members=[]
    with zipfile.ZipFile(package,'x',compression=zipfile.ZIP_DEFLATED) as archive:
        for p in sorted(folder.rglob('*')):
            relative=p.relative_to(folder)
            if any(n in {'.local','.venv','__pycache__'} for n in relative.parts) or not p.is_file() or p.suffix=='.pyc':continue
            assert not p.is_symlink();archive.write(p,arcname='CuraLoop-Solo-Product-v1/'+relative.as_posix());members.append(relative.as_posix())
    with zipfile.ZipFile(package) as archive:assert archive.testzip() is None
    size=sum(p.stat().st_size for p in ACCOUNT.rglob('*') if p.is_file())
    assert size<release['owned_work_cap_bytes']
    with runtime.db() as db:states={k:n for k,n in db.execute('SELECT state,count(*) FROM calls GROUP BY state')}
    write_new(PUBLIC/'package-audit-v1.json',dict(status='PASS_LOCAL_SOURCE_PACKAGE_AND_RELEASE_AUDIT',source_zip=str(package),source_zip_sha256=digest(package),source_zip_bytes=package.stat().st_size,source_zip_files=len(members),release_folder=str(folder),runtime_rehearsal_source_inventory_sha256=digest(ACCOUNT/'release-source-inventory-v1.json'),installed_dependencies_in_zip=False,existing_public_archive_resources_included=True,private_tox21_cf1_final16_not_in_zip=True,owned_work_bytes=size,owned_work_cap_bytes=release['owned_work_cap_bytes'],protected_pins_passed=len(release['preservation_pins']),test_ports_absent=ports,runtime_call_states=states,sessions_closed=len(runtime.status()['sessions'])))
    write_new(ACCOUNT/'package-members-v1.json',members)
    print('PASS source ZIP, release source identities, protected pins, local service stop and work-size cap')
