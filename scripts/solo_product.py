"""Single-owner localhost launcher; never starts a model implicitly."""
import argparse,json,os,secrets,socket,subprocess,sys,time,urllib.request,urllib.error,webbrowser
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'src'),str(ROOT)]

def api(port,path,body=None):
    request=urllib.request.Request('http://127.0.0.1:'+str(port)+path,data=None if body is None else json.dumps(body).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(request,timeout=240) as response:return json.loads(response.read())

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['start','serve','status','stop','backup','restore'])
    parser.add_argument('--data',type=Path,default=ROOT/'.local/solo-owner')
    parser.add_argument('--port',type=int,default=8765)
    parser.add_argument('--open',action='store_true')
    parser.add_argument('--archive',type=Path)
    parser.add_argument('--destination',type=Path)
    args=parser.parse_args();data=args.data.resolve()
    if args.data.is_symlink():raise ValueError('Data directory must not be a symlink')
    if not 1024<=args.port<=65535:raise ValueError('Choose an unprivileged localhost port')
    if args.action=='restore':
        if args.archive is None or args.destination is None:parser.error('restore requires --archive and a new --destination')
        from curaloop_rd.solo_runtime_v1.backup import restore_backup
        print(json.dumps(restore_backup(args.archive,args.destination)));return
    data.mkdir(parents=True,exist_ok=True);receipt=data/'launcher.json'
    if args.action=='serve':
        token=os.environ.pop('CURALOOP_SOLO_STOP_TOKEN')
        os.environ['CURALOOP_STORAGE_PATH']=str(data/'app.sqlite3')
        os.environ.setdefault('CURALOOP_PRODUCT_RUNTIME_PATH',str(data/'model-runtime'))
        import uvicorn
        from fastapi import HTTPException
        from pydantic import BaseModel,ConfigDict
        from api.main import create_app
        application=create_app(data/'app.sqlite3')
        class StopRequest(BaseModel):
            model_config=ConfigDict(extra='forbid')
            token:str
        server=uvicorn.Server(uvicorn.Config(application,host='127.0.0.1',port=args.port,workers=1,log_level='info'))
        @application.post('/api/v1/solo-product/shutdown')
        def shutdown(body:StopRequest):
            if not secrets.compare_digest(token,body.token):raise HTTPException(403,'Unknown owner launcher session')
            if application.state.local_workflow_active:raise HTTPException(409,'Finish or cancel the active workflow first')
            if any(s['state']!='CLOSED' for s in application.state.solo_runtime.status()['sessions']):raise HTTPException(409,'Stop and collect the model session first')
            server.should_exit=True
            return {'status':'STOPPING_OWNER_APP','model_started':False}
        # Register before the catch-all SPA route.
        route=application.router.routes.pop();application.router.routes.insert(0,route)
        server.run();return
    if args.action=='start':
        if not (ROOT/'frontend/dist/index.html').is_file():raise ValueError('Built frontend missing: run npm run build in frontend first')
        if receipt.exists():
            old=json.loads(receipt.read_text())
            try:
                api(old['port'],'/api/v1/health')
            except (OSError,urllib.error.URLError):pass
            else:raise ValueError('A server answers at the recorded port. Review status before starting another process.')
        with socket.socket() as probe:probe.bind(('127.0.0.1',args.port))
        token=secrets.token_urlsafe(32);env=dict(os.environ,CURALOOP_SOLO_STOP_TOKEN=token,PYTHONPATH=os.pathsep.join([str(ROOT/'src'),str(ROOT)]),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
        command=[sys.executable,str(Path(__file__).resolve()),'serve','--data',str(data),'--port',str(args.port)]
        with (data/'server.stdout.log').open('ab') as output,(data/'server.stderr.log').open('ab') as error:
            child=subprocess.Popen(command,cwd=ROOT,env=env,stdout=output,stderr=error,creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0)
        receipt.write_text(json.dumps(dict(pid=child.pid,port=args.port,token=token,data=str(data),python=sys.executable,started_epoch=time.time()),indent=2),encoding='utf-8')
        for _ in range(80):
            if child.poll() is not None:raise RuntimeError('Local app failed to start; inspect the saved server logs')
            try:api(args.port,'/api/v1/health');break
            except (OSError,urllib.error.URLError):time.sleep(.25)
        else:raise TimeoutError('Startup not confirmed; original process/logs retained. Do not start a duplicate.')
        url='http://127.0.0.1:'+str(args.port)+'/workflow'
        print(json.dumps(dict(status='RUNNING_LOCALHOST',url=url,model_started=False,data=str(data))))
        if args.open:webbrowser.open(url)
        return
    if not receipt.exists():raise ValueError('No owner launcher receipt in this data directory')
    owner=json.loads(receipt.read_text());port=owner['port']
    if args.action=='status':
        print(json.dumps(dict(health=api(port,'/api/v1/health'),runtime=api(port,'/api/v1/solo-product/runtime'))));return
    if args.action=='stop':
        print(json.dumps(api(port,'/api/v1/solo-product/shutdown',{'token':owner['token']})))
        for _ in range(80):
            try:api(port,'/api/v1/health')
            except (OSError,urllib.error.URLError):print('Owner localhost server stopped');return
            time.sleep(.25)
        raise TimeoutError('Shutdown requested; process exit not yet confirmed')
    if args.action=='backup':
        if args.archive is None:parser.error('backup requires a new --archive path')
        destination=args.archive.resolve()
        if destination.exists():raise ValueError('Backup destination already exists')
        destination.parent.mkdir(parents=True,exist_ok=True)
        with urllib.request.urlopen('http://127.0.0.1:'+str(port)+'/api/v1/solo-product/backup',timeout=30) as response,destination.open('xb') as output:
            while block:=response.read(1024**2):output.write(block)
        print(json.dumps(dict(status='WORKFLOW_BACKUP_SAVED',archive=str(destination),runtime_sessions_included=False)))
if __name__=='__main__':main()
