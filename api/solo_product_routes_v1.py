"""Local-owner product runtime, real source examples and workflow backup routes."""
import os
import threading
from pathlib import Path
from uuid import uuid4
from fastapi import APIRouter,HTTPException
from fastapi.responses import FileResponse,PlainTextResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel,ConfigDict,Field,StrictInt
from curaloop_rd.solo_runtime_v1.client import RuntimeManager,ProductProvider,RuntimeConflict
from curaloop_rd.solo_runtime_v1.sources import ROOT,SAMPLES,sample_catalog
from curaloop_rd.solo_runtime_v1.backup import create_backup


class StartRuntime(BaseModel):
    model_config=ConfigDict(extra='forbid')
    seconds:StrictInt=Field(default=900,ge=30,le=3600)
    cpu_seconds:StrictInt=Field(default=1800,ge=30,le=7200)
    max_calls:StrictInt=Field(default=24,ge=1,le=96)


def install_solo_product_routes(app,base):
    base=Path(base);router=APIRouter(prefix='/api/v1/solo-product');action_lock=threading.Lock()
    try:
        control=Path(os.environ.get('CURALOOP_PRODUCT_RUNTIME_PATH') or base.parent/(base.stem+'-model-runtime'))
        limit=os.environ.get('CURALOOP_PRODUCT_MODEL_ATTEMPT_LIMIT')
        manager=RuntimeManager(control,lifetime_limit=int(limit) if limit else None);manager.recover()
        app.state.solo_runtime=manager
        if app.state.local_workflow_store is not None:app.state.local_workflow_provider=ProductProvider(manager)
    except (OSError,ValueError):
        manager=None;app.state.solo_runtime=None

    def require():
        if manager is None:raise HTTPException(503,'Product runtime storage needs review; original data retained')
        return manager

    @router.get('/runtime')
    def status():return require().status()

    @router.post('/runtime/start')
    def start(body:StartRuntime):
        if not action_lock.acquire(blocking=False):raise HTTPException(409,'A runtime action is already in progress')
        try:return require().start(seconds=body.seconds,cpu_seconds=body.cpu_seconds,max_calls=body.max_calls)
        except (RuntimeError,OSError,ValueError) as e:raise HTTPException(409,str(e)) from e
        finally:action_lock.release()

    @router.post('/runtime/{sid}/stop')
    def stop(sid:str):
        if not action_lock.acquire(blocking=False):raise HTTPException(409,'A runtime action is already in progress')
        try:return require().stop(sid)
        except (RuntimeError,OSError,ValueError) as e:raise HTTPException(409,str(e)) from e
        finally:action_lock.release()

    @router.get('/samples')
    def samples():return dict(workflow='Compound Library QC & Physicochemical Triage',items=sample_catalog(),scientific_synthetic_values=False)

    @router.get('/samples/{identity}')
    def sample(identity:str):
        if identity not in SAMPLES:raise HTTPException(404,'Unknown real-source example')
        p=ROOT/'examples/solo-product-real'/SAMPLES[identity][0]
        return PlainTextResponse(p.read_text(encoding='utf-8'),media_type='text/csv',headers={'Cache-Control':'no-store'})

    @router.get('/backup')
    def backup():
        store=app.state.local_workflow_store
        if store is None:raise HTTPException(503,'Workflow storage is unavailable')
        with app.state.local_workflow_lock:
            if app.state.local_workflow_active:raise HTTPException(409,'Finish or cancel active workflows before backup')
            output=base.parent/(base.stem+'-backups')/('curaloop-workflows-'+uuid4().hex+'.zip')
            try:create_backup(store,output)
            except (OSError,ValueError) as e:raise HTTPException(409,str(e)) from e
        return FileResponse(output,filename=output.name,media_type='application/zip',headers={'Cache-Control':'no-store'})

    app.include_router(router)
    from .solo_restore_routes_v1 import install_restore_routes
    install_restore_routes(app,base)
    archive=ROOT/'docs/05_product/metadata-workspace-v2'
    if archive.is_dir():
        app.mount('/archive/c-workspace',StaticFiles(directory=archive,html=True),name='c-workspace-archive')
