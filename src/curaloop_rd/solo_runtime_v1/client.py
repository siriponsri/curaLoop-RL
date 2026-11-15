"""Single-user product sessions. No historical research account imports."""
import base64
import hashlib
import json
import os
import re
import sqlite3
import subprocess
import time
from contextlib import contextmanager
from pathlib import Path, PurePosixPath
from uuid import uuid4

MODEL = "hf.co/scb10x/typhoon2.1-gemma3-12b-gguf:Q4_K_M"
DIGEST = "ab914ef406c9a78e2a8893eaa3b0ef78049f6c4e2703626433028e838d3a168b"
DEFAULT_GPU = "GPU-044a8b11-4729-458b-a07b-297e45439419"
ACTIVE = {"PREPARING", "ACTIVE", "START_FAILED", "RECOVERY_REQUIRED", "STOP_FAILED", "STOPPING"}


class RuntimeConflict(ValueError):
    pass


class RuntimeManager:
    def __init__(self, root, *, lifetime_limit=None):
        self.root = Path(root).resolve()
        if Path(root).is_symlink():
            raise ValueError("Runtime storage cannot be a symlink")
        self.root.mkdir(parents=True, exist_ok=True)
        self.database = self.root / "runtime.sqlite3"
        self.lifetime_limit = lifetime_limit
        with self.db() as db:
            version = db.execute("PRAGMA user_version").fetchone()[0]
            if version not in (0, 1):
                raise ValueError("Unsupported runtime database version")
            db.execute("CREATE TABLE IF NOT EXISTS sessions(id TEXT PRIMARY KEY, state TEXT NOT NULL, payload TEXT NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS calls(id TEXT PRIMARY KEY, session_id TEXT NOT NULL, state TEXT NOT NULL, payload TEXT NOT NULL)")
            db.execute("PRAGMA user_version=1")

    @contextmanager
    def db(self):
        db = sqlite3.connect(self.database, timeout=10)
        db.execute("PRAGMA busy_timeout=10000")
        try:
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()

    def read(self, sid):
        if not re.fullmatch(r"[0-9a-f]{32}", sid):
            raise ValueError("Invalid runtime session")
        with self.db() as db:
            r = db.execute("SELECT payload FROM sessions WHERE id=?", (sid,)).fetchone()
        if r is None:
            raise FileNotFoundError(sid)
        return json.loads(r[0])

    def put(self, row):
        with self.db() as db:
            db.execute("UPDATE sessions SET state=?,payload=? WHERE id=?", (row["state"], json.dumps(row), row["session_id"]))

    def status(self):
        with self.db() as db:
            rows = [json.loads(x[0]) for x in db.execute("SELECT payload FROM sessions ORDER BY rowid DESC")]
            count = db.execute("SELECT count(*) FROM calls").fetchone()[0]
        result = []
        for row in rows:
            public = {k: row[k] for k in ["session_id", "state", "expires_epoch", "max_calls", "model", "model_digest", "gpu_uuid"]}
            with self.db() as db:
                public["attempts"] = db.execute("SELECT count(*) FROM calls WHERE session_id=?", (row["session_id"],)).fetchone()[0]
            public["available"] = row["state"] == "ACTIVE" and time.time() < row["expires_epoch"] - 10 and public["attempts"] < row["max_calls"] and (self.lifetime_limit is None or count < self.lifetime_limit)
            result.append(public)
        return {"sessions": result, "total_attempts": count, "lifetime_limit": self.lifetime_limit, "automatic_start": False}

    def recover(self):
        with self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            for sid, state, raw in db.execute("SELECT id,state,payload FROM sessions").fetchall():
                if state in ACTIVE and state != "RECOVERY_REQUIRED":
                    row = json.loads(raw)
                    row.update(state="RECOVERY_REQUIRED", recovery="Explicit owner stop/review required; no inference replay")
                    db.execute("UPDATE sessions SET state=?,payload=? WHERE id=?", (row["state"], json.dumps(row), sid))

    def _remote(self, row, action, **fields):
        source = row["worker_source"]
        payload = dict(fields, action=action, session_id=row["session_id"], gpu_uuid=row["gpu_uuid"], worker_sha256=row["worker_sha256"])
        encoded = base64.b64encode(source.encode()).decode()
        command = "python3 -c \"import base64;exec(base64.b64decode('" + encoded + "'))\""
        call = subprocess.run(["ssh", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=15", "100.77.149.83", command], input=json.dumps(payload, ensure_ascii=False), capture_output=True, text=True, encoding="utf-8", timeout=240)
        folder = self.root / row["session_id"]
        folder.mkdir(exist_ok=True)
        name = f"{time.time_ns()}-{action}.json"
        (folder / name).write_text(json.dumps(dict(action=action, exit_code=call.returncode, stdout=call.stdout, stderr=call.stderr), ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
        if call.returncode:
            raise RuntimeError("Owned model runtime action failed; original transport receipt retained: " + action + " " + call.stderr[-800:])
        return json.loads(call.stdout)

    def start(self, *, seconds=600, cpu_seconds=1200, max_calls=24, gpu_uuid=DEFAULT_GPU, probe=False):
        if not 30 <= seconds <= 3600 or not 30 <= cpu_seconds <= 7200 or not 1 <= max_calls <= 96:
            raise ValueError("Invalid bounded runtime limits")
        if gpu_uuid not in {DEFAULT_GPU, "GPU-277ccc57-c3e5-0731-cd49-f4f8695f7089"}:
            raise ValueError("Unregistered GPU")
        sid = uuid4().hex
        source = Path(__file__).with_name("remote_worker.py").read_text(encoding="utf-8")
        row = dict(session_id=sid, state="PREPARING", expires_epoch=time.time()+seconds, max_calls=max_calls, model=MODEL, model_digest=DIGEST, gpu_uuid=gpu_uuid, worker_source=source, worker_sha256=hashlib.sha256(source.encode()).hexdigest())
        with self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            if db.execute("SELECT count(*) FROM sessions WHERE state IN ("+",".join("?" for _ in ACTIVE)+")", tuple(ACTIVE)).fetchone()[0]:
                raise RuntimeConflict("Stop or review the existing runtime session first")
            if self.lifetime_limit is not None and db.execute("SELECT count(*) FROM calls").fetchone()[0] >= self.lifetime_limit:
                raise RuntimeConflict("Configured lifetime attempt ceiling reached")
            db.execute("INSERT INTO sessions VALUES (?,?,?)", (sid, row["state"], json.dumps(row)))
        try:
            session = {k: row[k] for k in ["session_id", "expires_epoch", "max_calls", "model", "model_digest"]}
            session["remote_root"] = "/home/chaw/curaloop-tasks/solo-runtime-"+sid
            row["bootstrap"] = self._remote(row, "bootstrap", session=session, worker_source=source)
            lease = "guard-probe-"+sid if probe else "product-"+sid
            row["lease_id"] = lease
            self.put(row)
            row["started"] = self._remote(row, "start", lease_id=lease, gpu_cap_seconds=seconds, cpu_cap_seconds=cpu_seconds)
            row["state"] = "ACTIVE"
            self.put(row)
        except BaseException as e:
            row.update(state="START_FAILED", error=type(e).__name__+": "+str(e)[:1000])
            self.put(row)
            raise
        return self.status()

    def active(self):
        for row in self.status()["sessions"]:
            if row["available"]:
                return self.read(row["session_id"])
        raise RuntimeConflict("No active owner-started product model session")

    def generate(self, call_id, messages, *, schema, max_tokens=512):
        row = self.active()
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,120}", call_id) or not 1 <= max_tokens <= 1024:
            raise ValueError("Invalid model request")
        record = dict(call_id=call_id, session_id=row["session_id"], state="STARTED", started_epoch=time.time())
        with self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            if db.execute("SELECT count(*) FROM calls WHERE session_id=? AND state IN ('STARTED','FAILED_OR_UNKNOWN')",(row["session_id"],)).fetchone()[0]:
                raise RuntimeConflict("An in-flight/unknown model attempt requires review")
            count = db.execute("SELECT count(*) FROM calls WHERE session_id=?", (row["session_id"],)).fetchone()[0]
            total = db.execute("SELECT count(*) FROM calls").fetchone()[0]
            if count >= row["max_calls"] or (self.lifetime_limit is not None and total >= self.lifetime_limit):
                raise RuntimeConflict("Model attempt ceiling reached")
            try:
                db.execute("INSERT INTO calls VALUES (?,?,?,?)", (call_id,row["session_id"],"STARTED",json.dumps(record)))
            except sqlite3.IntegrityError as e:
                raise RuntimeConflict("An attempted call cannot be replayed") from e
        try:
            response = self._remote(row,"infer",lease_id=row["lease_id"],call_id=call_id,messages=messages,seed=17,max_tokens=max_tokens,format=schema)
            record.update(state="REAL_RESPONSE",response=response)
        except BaseException as e:
            record.update(state="FAILED_OR_UNKNOWN",error=type(e).__name__+": "+str(e)[:1000])
            raise
        finally:
            with self.db() as db:
                db.execute("UPDATE calls SET state=?,payload=? WHERE id=?", (record["state"],json.dumps(record),call_id))
        return dict(raw=response["response"]["message"]["content"],model=response["model"],model_digest=response["model_digest"],tokens=response["response"].get("eval_count"),prompt_tokens=response["response"].get("prompt_eval_count"),wall_seconds=response["wall_seconds"],paid_cost_usd=0,provider_fallback=False,original_receipt=response)

    def stop(self, sid):
        row = self.read(sid)
        if row["state"] == "CLOSED":
            return self.status()
        row["state"]="STOPPING"
        self.put(row)
        try:
            proof=self.root/sid/"verified-return.json"
            if proof.is_file():
                try:
                    row["absence"]=self._remote(row,"absence")
                    row["state"]="CLOSED";self.put(row);return self.status()
                except RuntimeError:
                    pass
            if "lease_id" in row:
                row["stopped"] = self._remote(row,"stop",lease_id=row["lease_id"])
            exported = self._remote(row,"collect")
            folder = self.root/sid/"returned"
            folder.mkdir(exist_ok=True)
            assert set(exported["files"]) == set(exported["payload"])
            for name,meta in exported["files"].items():
                rel = PurePosixPath(name)
                if rel.is_absolute() or ".." in rel.parts:
                    raise ValueError("Unsafe returned path")
                target = folder.joinpath(*rel.parts)
                target.parent.mkdir(parents=True,exist_ok=True)
                data = base64.b64decode(exported["payload"][name],validate=True)
                assert len(data)==meta["bytes"] and hashlib.sha256(data).hexdigest()==meta["sha256"]
                if target.exists():
                    assert target.is_file() and not target.is_symlink() and target.read_bytes()==data
                else:
                    with target.open("xb") as f:
                        f.write(data)
                assert hashlib.sha256(target.read_bytes()).hexdigest()==meta["sha256"]
            (folder.parent/"return-manifest.json").write_text(json.dumps(exported["files"],indent=2),encoding="utf-8",newline="\n")
            proof.write_text(json.dumps({"status":"PASS_LOCAL_FULL_RETURN_REREAD","files":exported["files"]}),encoding="utf-8",newline="\n")
            row["cleanup"] = self._remote(row,"cleanup",verified_manifest=exported["files"])
            row["absence"] = self._remote(row,"absence")
            row["state"] = "CLOSED"
            with self.db() as db:
                for cid,raw in db.execute("SELECT id,payload FROM calls WHERE session_id=? AND state='STARTED'",(sid,)).fetchall():
                    value=json.loads(raw);value["state"]="INTERRUPTED_UNKNOWN"
                    db.execute("UPDATE calls SET state=?,payload=? WHERE id=?",(value["state"],json.dumps(value),cid))
        except BaseException as e:
            row.update(state="STOP_FAILED",error=type(e).__name__+": "+str(e)[:1000])
            self.put(row)
            raise
        self.put(row)
        return self.status()

    def probe(self,sid,kind):
        row=self.read(sid)
        return self._remote(row,"probe",lease_id=row["lease_id"],kind=kind)


class ProductProvider:
    def __init__(self, manager):
        self.manager = manager

    def available(self):
        try:
            self.manager.active()
            return True
        except (OSError,ValueError,sqlite3.Error):
            return False

    def generate(self,call_id,messages):
        if call_id.endswith("-export"):
            schema={"type":"object","properties":{"action":{"const":"export"}},"required":["action"],"additionalProperties":False}
        else:
            schema={"type":"object","properties":{"action":{"type":"string","enum":["compute","clarify","refuse"]},"parameters":{"anyOf":[{"type":"object","properties":{k:{"type":"number"} for k in ['molecular_weight_max','logp_max','tpsa_max']},"required":['molecular_weight_max','logp_max','tpsa_max'],"additionalProperties":False},{"type":"null"}]},"reason":{"type":"string"}},"required":["action","parameters","reason"],"additionalProperties":False}
        return self.manager.generate(call_id,messages,schema=schema)
