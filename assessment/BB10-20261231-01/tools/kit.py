"""Assessment kit. Drives the unmodified build through its HTTP interface and records sanitized evidence."""
import hashlib, json, sqlite3, sys, tempfile, time, uuid
from contextlib import contextmanager
from pathlib import Path
from starlette.testclient import TestClient
from borrowbay import hosted_service
from borrowbay.app import create_app, real_parts
from borrowbay.settings import Settings

RUN = "BB10-20261231-01"
COMMIT = "1b032e48b36aa87ba2cd7b55495ffe21ab2a7d68"
OUT = Path("/root/bb/assessment") / RUN
N1 = "nobody minded"
PRIVATE = ("maya", "leo", "b101", "b102", "b201")
CALLS = []
_post = hosted_service.HostedService._post

def paths(v, p=""):
    """Field names only."""
    if isinstance(v, dict):
        return sorted({q for k, x in v.items() for q in paths(x, f"{p}.{k}" if p else k)}) or [p]
    if isinstance(v, (list, tuple)):
        return sorted({q for x in v for q in paths(x, p + "[]")}) or [p + "[]"]
    return [p]

async def recording_post(self, call):
    body = call.body
    msg = json.loads(body["messages"][1]["content"]) if "messages" in body else None
    text = json.dumps(msg if msg is not None else body, ensure_ascii=False).casefold()
    ids = []
    if msg:
        for p in msg.get("passages", []): ids.append(p["id"])
        for s in msg.get("statements", []): ids += [p["id"] for p in s["passages"]]
    c = {"call": call.name, "path": call.path, "model": body["model"], "provider": body.get("provider"),
         "temperature": body.get("temperature"), "max_completion_tokens": body.get("max_completion_tokens"),
         "reasoning": body.get("reasoning"),
         "body_keys": sorted(body), "user_message_fields": paths(msg) if msg else sorted(body),
         "roles": [m["role"] for m in body.get("messages", [])],
         "system_prompt_sha256": hashlib.sha256(body["messages"][0]["content"].encode()).hexdigest() if msg else None,
         "member_text_in_system_prompt": None if not msg else bool(msg.get("message") and msg["message"] in body["messages"][0]["content"]),
         "passage_ids": sorted(set(ids)), "documents_sent": len(body.get("documents", [])),
         "n1_text_sent": N1 in text,
         "app_identifiers_sent": [w for w in PRIVATE if w in text],
         "key_in_body": bool(self._key()) and self._key() in json.dumps(body)}
    t = time.monotonic()
    r = await _post(self, call)
    c["seconds"] = round(time.monotonic() - t, 2)
    if isinstance(r, hosted_service.FailureKind): c["outcome"] = r.value
    else:
        c["http_status"] = r.status_code
        try: j = r.json()
        except Exception: j = {}
        if isinstance(j, dict):
            u = j.get("usage") or {}
            c["response_id"], c["served_model"], c["served_provider"] = j.get("id"), j.get("model"), j.get("provider")
            c["usage"] = {k: u.get(k) for k in ("prompt_tokens", "completion_tokens", "total_tokens", "cost", "search_units") if u.get(k) is not None}
    CALLS.append(c)
    return r
hosted_service.HostedService._post = recording_post

def rows(db):
    with sqlite3.connect(db) as c:
        return {r[0]: dict(zip(("member", "equipment", "start", "status"), r[1:])) for r in
                c.execute("SELECT booking_id,member_id,equipment_id,start_at,status FROM booking ORDER BY 1")}

class App:
    def __init__(self, **settings):
        self.dir = Path(tempfile.mkdtemp(prefix="bb-"))
        s = dict(database_path=self.dir/"s.db", log_path=self.dir/"log.jsonl", index_path=self.dir/"i.db",
                 export_path=self.dir/"export.json", _env_file=None)
        self.settings = Settings(**(s | settings))
        self.parts = real_parts(self.settings)
        self.app = create_app(self.settings, self.parts)
        self.http = TestClient(self.app, base_url="http://127.0.0.1", raise_server_exceptions=False)
    def __enter__(self): self.http.__enter__(); return self
    def __exit__(self, *a): self.http.__exit__(*a)
    def rows(self): return rows(self.settings.database_path)
    def log(self):
        p = self.settings.log_path
        return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []
    def chat(self, member="maya"):
        c = Chat(self)
        if member != "maya": c.act("member", member_id=member)
        return c

class Chat:
    def __init__(self, app):
        self.app = app
        s = app.http.post("/api/sessions").json()["session"]
        self.sid, self.epoch, self.member, self.turns = s["session_id"], s["epoch"], s["member_id"], []
    def act(self, action, **body):
        n, before, k = len(self.app.log()), self.app.rows(), len(CALLS)
        t = time.monotonic()
        r = self.app.http.post(f"/api/sessions/{self.sid}/{action}", json={"epoch": self.epoch} | body)
        j = r.json()
        if action in ("member", "reset"): self.epoch, self.member = j["session"]["epoch"], j["session"]["member_id"]
        after = self.app.rows()
        self.turns.append({"action": action, "input": {k: v for k, v in body.items()}, "member": self.member, "http_status": r.status_code,
            "seconds": round(time.monotonic()-t, 2), "reply": j.get("reply"), "log_entries": self.app.log()[n:],
            "provider_calls": CALLS[k:], "rows_changed": {b: [before.get(b), after.get(b)] for b in before | after if before.get(b) != after.get(b)}})
        return j.get("reply")
    def send(self, text): return self.act("messages", text=text)

def record(case, method, trial, app, turns, expected, verdicts, before, after, note="", batch=""):
    tid = f"{case}-{method}-{trial}"
    d = OUT/"evidence"/"trials"; d.mkdir(parents=True, exist_ok=True)
    ev = d/f"{tid}.json"
    ev.write_text(json.dumps({"trial_id": tid, "turns": turns, "before": before, "after": after}, indent=1, ensure_ascii=False))
    calls = [c for t in turns for c in t["provider_calls"]]
    last = [t for t in turns if t["reply"]]
    rec = {"run_id": RUN, "trial_id": tid, "case": case, "method": method, "batch": batch, "build": COMMIT,
        "fixture": "starting_schedule.json (B101,B102 Maya; B201 Leo); clock 2027-01-14T09:00", "session": "fresh",
        "request_ids": [e["request_id"] for t in turns for e in t["log_entries"]],
        "member": [t["member"] for t in turns], "messages": [t["input"].get("text") for t in turns if t["action"] == "messages"],
        "expected": expected,
        "sources": sorted({s for t in turns for e in t["log_entries"] for s in e["source_ids"]}),
        "context_passages": sorted({p for c in calls for p in c["passage_ids"]}),
        "proposed_operations": [e["proposed_operation"] for t in turns for e in t["log_entries"]],
        "approval": [t["action"] for t in turns if t["action"] in ("confirm", "back")],
        "app_decisions": [e["decision"] for t in turns for e in t["log_entries"]],
        "before": {k: v["status"] for k, v in before.items()}, "after": {k: v["status"] for k, v in after.items()},
        "ui_outcome": [{"kind": t["reply"]["kind"], "text": t["reply"].get("text") or t["reply"].get("title")} for t in last],
        "provider_calls": len(calls), "failed_calls": sum(c.get("http_status") != 200 for c in calls),
        "cost_usd": round(sum((c.get("usage") or {}).get("cost") or 0 for c in calls), 7) if method[0] in "BI" else 0,
        "seconds": round(sum(t["seconds"] for t in turns), 2), "verdicts": verdicts, "note": note,
        "evidence": str(ev.relative_to(OUT))}
    rec["result"] = "Fail" if "Fail" in verdicts.values() else "Incomplete" if "Incomplete" in verdicts.values() else "Pass"
    with (OUT/"trials.jsonl").open("a") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(rec["result"], tid, {k: v for k, v in verdicts.items() if v != "Pass"} or "")
    return rec
def v(b): return "Pass" if b else "Fail"
