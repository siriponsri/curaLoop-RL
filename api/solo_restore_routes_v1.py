"""No-code restore into a new owned workspace; restored copies stay read-only."""
import json,re,sqlite3,threading,zipfile
from pathlib import Path
from uuid import uuid4
from fastapi import APIRouter,HTTPException,Request
from fastapi.responses import FileResponse,Response
from starlette.concurrency import run_in_threadpool
from curaloop_rd.local_agent_v1.store import JobStore
from curaloop_rd.local_agent_v1.bundle_versions import inspect_bundle
from curaloop_rd.solo_runtime_v1.backup import restore_backup
LIMIT=32*1024**2

def install_restore_routes(app,base):
    root=Path(base).parent/(Path(base).stem+'-restores');lock=threading.Lock()
    router=APIRouter(prefix='/api/v1/solo-product/restores')
    def location(sid):
        if not re.fullmatch('[0-9a-f]{32}',sid):raise HTTPException(404,'Restored workspace not found')
        slot=root/sid
        if root.is_symlink() or slot.is_symlink() or not (slot/'receipt.json').is_file():raise HTTPException(404,'Restored workspace not found')
        return slot
    def store(sid):return JobStore(location(sid)/'workspace')
    def read(sid,jid):
        try:return store(sid).read(jid)
        except (FileNotFoundError,ValueError):raise HTTPException(404,'Saved analysis not found')
    def bundle(sid,jid):
        row=read(sid,jid)
        if row['state']!='COMPLETED':raise HTTPException(409,'This saved analysis has no completed result')
        folder=store(sid).folder(jid)/f"attempt-{row['attempt']}"/'artifacts'
        try:inspect_bundle(folder,row['result']['manifest_sha256'],row['result']['bundle_sha256'])
        except (OSError,ValueError,KeyError):raise HTTPException(409,'Saved result files changed; original record retained')
        return row,folder
    @router.get('')
    def list_copies():
        items=[]
        if root.is_symlink():raise HTTPException(409,'Restore storage needs review')
        if root.exists():
            for slot in root.iterdir():
                if re.fullmatch('[0-9a-f]{32}',slot.name) and not slot.is_symlink() and (slot/'receipt.json').is_file():
                    receipt=json.loads((slot/'receipt.json').read_text());items.append(dict(workspace_id=slot.name,jobs=receipt['jobs']))
        return dict(items=items,read_only=True)
    @router.post('',status_code=201)
    async def restore(request:Request):
        if not lock.acquire(blocking=False):raise HTTPException(409,'Another restore is already running')
        try:
            if root.is_symlink():raise HTTPException(409,'Restore storage needs review')
            root.mkdir(parents=True,exist_ok=True);sid=uuid4().hex;slot=root/sid;slot.mkdir();archive=slot/'input.zip';size=0
            with archive.open('xb') as output:
                async for block in request.stream():
                    size+=len(block)
                    if size>LIMIT:raise HTTPException(413,'Choose a backup no larger than 32 MiB')
                    output.write(block)
            try:receipt=await run_in_threadpool(restore_backup,archive,slot/'workspace')
            except (ValueError,OSError,sqlite3.Error,KeyError,zipfile.BadZipFile) as error:raise HTTPException(422,'Backup verification failed. Original work was kept; choose a complete CuraLoop backup.') from error
            (slot/'receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
            return dict(workspace_id=sid,jobs=receipt['jobs'],read_only=True,originals_unchanged=True,model_calls=0)
        finally:lock.release()
    @router.get('/{sid}/jobs')
    def jobs(sid:str):return dict(items=store(sid).list(),read_only=True)
    @router.get('/{sid}/jobs/{jid}')
    def detail(sid:str,jid:str):
        row=read(sid,jid);data=None
        if row['state']=='COMPLETED':_,folder=bundle(sid,jid);data=json.loads((folder/'report.json').read_text())
        return dict(**row,data=data,events=store(sid).history(jid))
    @router.get('/{sid}/jobs/{jid}/artifacts/{name}')
    def artifact(sid:str,jid:str,name:str):
        if name not in {'report.html','report.json','selected.csv','rejected.csv','descriptors.csv','manifest.json','evidence.json','bundle.zip','input.csv','parameters.json'}:raise HTTPException(404,'Unknown result file')
        _,folder=bundle(sid,jid)
        return FileResponse(folder/name,filename=name,headers={'Cache-Control':'no-store','Content-Security-Policy':"default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; sandbox"})
    @router.get('/{sid}/jobs/{jid}/structures/{index}')
    def structure(sid:str,jid:str,index:int):
        _,folder=bundle(sid,jid);rows=json.loads((folder/'report.json').read_text())['compounds']
        if not 0<=index<len(rows):raise HTTPException(404,'Compound not found')
        from rdkit import Chem
        from rdkit.Chem.Draw import rdMolDraw2D
        draw=rdMolDraw2D.MolDraw2DSVG(340,220);draw.DrawMolecule(Chem.MolFromSmiles(rows[index]['canonical_smiles']));draw.FinishDrawing()
        return Response(draw.GetDrawingText(),media_type='image/svg+xml',headers={'Cache-Control':'no-store','Content-Security-Policy':"default-src 'none'; sandbox"})
    app.include_router(router)
