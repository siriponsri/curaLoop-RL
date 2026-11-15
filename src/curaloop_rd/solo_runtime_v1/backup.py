"""Checksummed workflow backup and restoration into a new empty destination only."""
import hashlib
import json
import os
import re
import shutil
import sqlite3
import stat
import tempfile
import zipfile
from contextlib import closing
from datetime import datetime,timezone
from pathlib import Path,PurePosixPath

LIMIT=256*1024**2


def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        while b:=f.read(1024**2):h.update(b)
    return h.hexdigest()


def create_backup(store,output):
    from curaloop_rd.local_agent_v1.store import TERMINAL
    if any(r['state'] not in TERMINAL|{'AWAITING_REVIEW','NEEDS_CLARIFICATION'} for r in store.list()):
        raise ValueError('Finish or cancel active workflows before backup')
    output=Path(output).resolve();root=store.root.resolve()
    if output.is_relative_to(root) or output.exists():
        raise ValueError('Backup must be a new file outside the active workflow store')
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='curaloop-backup-',dir=output.parent) as temporary:
        snapshot=Path(temporary)/'jobs.sqlite3'
        with store.connect() as source, closing(sqlite3.connect(snapshot)) as destination:
            source.backup(destination)
            destination.commit()
        files={'jobs.sqlite3':snapshot}
        for p in root.iterdir():
            if p.is_symlink():raise ValueError('Workflow backup refuses symlinks')
            if p.is_dir():
                if len(p.name)!=32 or any(c not in '0123456789abcdef' for c in p.name):
                    raise ValueError('Unexpected workflow directory')
                for q in p.rglob('*'):
                    if q.is_symlink():raise ValueError('Workflow backup refuses symlinks')
                    if q.is_file():files[q.relative_to(root).as_posix()]=q
        if len(files)>10000 or sum(p.stat().st_size for p in files.values())>LIMIT:
            raise ValueError('Backup exceeds bounded product size')
        manifest=dict(schema='curaloop.solo.backup.v1',created_utc=datetime.now(timezone.utc).isoformat(),runtime_sessions_included=False,files={n:dict(bytes=p.stat().st_size,sha256=sha(p)) for n,p in files.items()})
        with zipfile.ZipFile(output,'x',compression=zipfile.ZIP_DEFLATED) as z:
            for n,p in files.items():z.write(p,arcname=n)
            z.writestr('backup-manifest.json',json.dumps(manifest,indent=2))
    return dict(status='PASS_WORKFLOW_BACKUP',file=str(output),sha256=sha(output),bytes=output.stat().st_size,files=len(files),runtime_sessions_included=False)


def restore_backup(archive,destination):
    from curaloop_rd.local_agent_v1.bundle_versions import inspect_bundle
    archive=Path(archive).resolve(strict=True);destination=Path(destination).resolve()
    if destination.exists() or destination.is_symlink():raise ValueError('Choose a new, nonexistent restore destination; originals are never overwritten')
    destination.parent.mkdir(parents=True,exist_ok=True)
    stage=Path(tempfile.mkdtemp(prefix='.curaloop-restore-',dir=destination.parent)).resolve()
    assert stage.parent==destination.parent and stage.name.startswith('.curaloop-restore-')
    try:
        with zipfile.ZipFile(archive) as z:
            names=z.namelist()
            if len(names)!=len(set(names)) or len(names)>10001:raise ValueError('Duplicate or oversized backup member list')
            if sum(x.file_size for x in z.infolist())>LIMIT:raise ValueError('Expanded backup exceeds size limit')
            manifest=json.loads(z.read('backup-manifest.json'))
            if manifest.get('schema')!='curaloop.solo.backup.v1' or manifest.get('runtime_sessions_included') is not False:raise ValueError('Unrecognized backup contract')
            if set(names)!=set(manifest['files'])|{'backup-manifest.json'}:raise ValueError('Backup inventory differs from manifest')
            for name,identity in manifest['files'].items():
                relative=PurePosixPath(name);member=z.getinfo(name)
                if relative.is_absolute() or '..' in relative.parts or '\\' in name or ':' in name or stat.S_ISLNK(member.external_attr>>16):raise ValueError('Unsafe backup member')
                if relative.parts[0]!='jobs.sqlite3' and (len(relative.parts[0])!=32 or any(c not in '0123456789abcdef' for c in relative.parts[0])):raise ValueError('Unexpected backup path')
                target=stage.joinpath(*relative.parts)
                if not target.resolve().is_relative_to(stage):raise ValueError('Restore escaped destination')
                target.parent.mkdir(parents=True,exist_ok=True);h=hashlib.sha256();size=0
                with z.open(name) as source,target.open('xb') as output:
                    while b:=source.read(1024**2):output.write(b);h.update(b);size+=len(b)
                if size!=identity['bytes'] or h.hexdigest()!=identity['sha256'] or sha(target)!=identity['sha256']:raise ValueError('Backup file identity mismatch')
        with closing(sqlite3.connect('file:'+str(stage/'jobs.sqlite3').replace('\\','/')+'?mode=ro',uri=True)) as db:
            if db.execute('PRAGMA integrity_check').fetchone()[0]!='ok' or db.execute('PRAGMA user_version').fetchone()[0]!=1:raise ValueError('Backup database integrity/version failure')
            rows=[json.loads(p[0]) for p in db.execute('SELECT payload FROM jobs')]
        for row in rows:
            if not re.fullmatch('[0-9a-f]{32}',row.get('job_id','')) or not isinstance(row.get('attempt'),int) or not 0<=row['attempt']<=10000:
                raise ValueError('Invalid saved workflow identity or attempt')
            if row['state']=='COMPLETED':
                folder=stage/row['job_id']/('attempt-'+str(row['attempt']))/'artifacts'
                inspect_bundle(folder,row['result']['manifest_sha256'],row['result']['bundle_sha256'])
        assert stage.resolve().parent==destination.parent and not destination.exists()
        os.replace(stage,destination)
        return dict(status='PASS_RESTORE_VERIFIED_NEW_DESTINATION',destination=str(destination),jobs=len(rows),files=len(manifest['files']),archive_sha256=sha(archive),runtime_reactivated=False,model_calls=0)
    finally:
        if stage.exists():
            assert stage.resolve()==stage and stage.parent==destination.parent and stage.name.startswith('.curaloop-restore-')
            shutil.rmtree(stage)
