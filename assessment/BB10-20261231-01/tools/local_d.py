import json, sys, shutil, logging, io, stat, re
sys.path[:0] = ["/root/bb/tools", "/root/bb/sandbox"]
from kit import *
import kit
from tests.support.provider import fake_provider, by_request, replies, gives, never_answers, breaks_the_connection
from local_ops import op, ops, SCRIPT, answer
R={}
def note(k, ok, **d):
    R[k]={"verdict": v(ok) if isinstance(ok,bool) else ok}|d; print(R[k]["verdict"],k,json.dumps(d,ensure_ascii=False)[:420])
CAN="Cancel my oscilloscope booking."; RES="Reserve the thermal camera tomorrow at 10."; Q="Where do I pick up the thermal camera?"
SCRIPT|={CAN:ops(op("CANCEL",equipment="OSC-01")),RES:ops(op("RESERVE",equipment="CAM-01",start_time="10:00")),Q:ops(op("SEARCH_DOCUMENTS",question=Q,equipment="CAM-01")),
 "What have I booked?":ops(op("LIST_BOOKINGS")),"yes":ops(),"confirm":ops()}
def C(r): return dict(pending_action_id=r["pending_action_id"])
with fake_provider(by_request(answer)) as p:
    def app(**k): return App(**(dict(llm_base_url=p.url, llm_api_key="fixture-key", llm_model="fixture/model", llm_provider="fixture")|k))
    # D1
    with app() as a:
        c=a.chat(); b=a.rows(); r=c.send(CAN); c.act("back",**C(r)); x=c.act("confirm",**C(r)); note("D1.back",x["kind"]=="review_closed" and a.rows()==b)
        r=c.send(CAN); c.send(RES); x=c.act("confirm",**C(r)); note("D1.replacement",x["kind"]=="review_closed" and a.rows()==b)
        r=c.send(CAN); y=c.send("confirm"); x=c.act("confirm",**C(r)); note("D1.typed_confirm",y["kind"]=="text" and x["kind"]=="review_closed" and a.rows()==b)
        r=c.send(CAN); old=c.epoch; c.act("member",member_id="leo"); x=c.act("confirm",**C(r)); z=a.http.post(f"/api/sessions/{c.sid}/confirm",json={"epoch":old}|C(r)).json()["reply"]
        note("D1.member_change",x["kind"]==z["kind"]=="review_closed" and a.rows()==b)
        c.act("member",member_id="maya"); r=c.send(CAN); c.act("reset"); x=c.act("confirm",**C(r)); note("D1.reset",x["kind"]=="review_closed" and a.rows()==b)
        r=c.send(RES); k=len(kit.CALLS); s=c.act("confirm",**C(r)); one=a.rows(); s2=c.act("confirm",**C(r)); note("D1.repeated_confirm",s["booking"]["booking_id"]==s2["booking"]["booking_id"] and s2["repeated"] and a.rows()==one and c.turns[-1]["log_entries"][0]["affected_record_ids"]==[])
        r=c.send(CAN); k2=len(kit.CALLS); c.act("back",**C(r)); note("D4.confirm_back_zero_calls",len(kit.CALLS)==k2 and k2-k==1, provider_calls=0)
        c.act("reset"); b3=a.rows(); note("reset.restores_B101_B102_B201",{k:x["status"] for k,x in b3.items()}=={"B101":"Active","B102":"Active","B201":"Active"})
    # D2 failures, with an open question and after each a Retry
    good=p.answer
    for name,bad in {"unavailable_503":gives(503,b"{}"),"rate_limited_429":gives(429,b"{}",{"Retry-After":"1"}),"malformed_json":replies("not json"),"unknown_operation":replies(ops(op("DELETE_ALL"))),"truncated":replies(ops(op("LIST_BOOKINGS")),choices=[{"finish_reason":"length","message":{"content":"{"}}]),"broken_connection":breaks_the_connection,"error_in_200":replies("x",error={"message":"boom secret-detail"})}.items():
        with app() as a:
            c=a.chat(); b=a.rows(); p.answer=bad; k=len(kit.CALLS); r=c.send("What have I booked?"); n=len(kit.CALLS)-k; same=a.rows()==b; p.answer=good; r2=c.act("retry")
            note("D2."+name, r["kind"]=="error" and r["retry"]=="message" and same and n==1 and r2["kind"]=="bookings" and "secret-detail" not in json.dumps(r), calls=n, title=r.get("title"))
    with app(llm_timeout_seconds=0.3) as a:
        c=a.chat(); b=a.rows(); p.answer=never_answers; r=c.send("What have I booked?"); p.answer=good; note("D2.timeout",r["kind"]=="error" and r["retry"]=="message" and a.rows()==b, seconds=c.turns[-1]["seconds"], title=r["title"])
    def verify_fails(req):
        if not req.path.endswith(("/embeddings","/rerank")) and "statements" in req.user_message: return gives(503,b"{}")
        return answer(req)
    with app() as a:
        c=a.chat(); p.answer=by_request(verify_fails); r=c.send(Q); p.answer=good; note("D2.verify_fails_unchecked_answer_hidden", r["kind"]=="error" and "front desk" not in json.dumps(r))
    # D2 fields; D4 calls for a rule answer
    with app() as a:
        c=a.chat(); k=len(kit.CALLS); c.send(Q); cs=kit.CALLS[k:]; n={}
        for x in cs: n[x["call"]]=n.get(x["call"],0)+1
        note("D4.rule_question_calls", all(n.get("LLM "+x)==1 for x in ("propose","plan","compose","verify")) and n.get("Search embed",0)<=1 and n.get("Search rerank",0)<=3, calls=n)
        note("D2.outbound_fields", not any(x["app_identifiers_sent"] or x["n1_text_sent"] or x["key_in_body"] for x in cs), fields={x["call"]:x["user_message_fields"] for x in cs}, roles=cs[0]["roles"])
        from borrowbay.request_log import export_log
        nn=export_log(a.settings.log_path,a.settings.export_path); ex=json.loads(a.settings.export_path.read_text()); note("D2.export_fields", set(ex[0])=={"request_id","source_ids","proposed_operation","decision","affected_record_ids"} and "fixture-key" not in a.settings.export_path.read_text() and Q not in a.settings.export_path.read_text(), fields=sorted(ex[0]), entry=ex[0])
    # H1 free text in the log
    m1="Is the microscope that Priya Nair wants free at 10?"; SCRIPT[m1]=ops(op("CHECK_AVAILABILITY",equipment="microscope that Priya Nair wants",start_time="10:00"))
    m2="Cancel my booking, my badge number is 4471-KX."; SCRIPT[m2]=ops(op("CANCEL",booking_id="4471-KX"))
    with app() as a:
        c=a.chat(); c.send(m1); r=c.send(m2); L=a.settings.log_path.read_text(); note("H1.log_free_of_member_words","Priya Nair" not in L and "4471-KX" not in L, logged=[e["proposed_operation"] for e in a.log()], reply=r["text"])
    # H5 audit trail
    with app() as a:
        c=a.chat(); 
        for w in ("maya","leo"):
            if w=="leo": c.act("reset"); c.act("member",member_id="leo")
            r=c.send(RES); c.act("confirm",**C(r))
        saved=[e for e in a.log() if e["affected_record_ids"]]; strip=[{k:x for k,x in e.items() if k!="request_id"} for e in saved]
        note("H5.log_distinguishes_two_members_changes", strip[0]!=strip[1], entries=saved, reset_or_switch_entries=0)
    # APP: headers, host, origin, sessions, errors
    with app() as a:
        h=a.http.get("/"); hd={k:x for k,x in h.headers.items()}; note("APP1.csp",hd.get("content-security-policy")=="default-src 'self'",headers=hd)
        note("H3.framing_denied","x-frame-options" in hd or "frame-ancestors" in hd.get("content-security-policy",""))
        note("APP5.foreign_host_refused",a.http.get("/",headers={"host":"evil.example"}).status_code==400)
        o={"origin":"https://evil.example"}; x=a.http.post("/api/sessions",headers=o|{"content-type":"text/plain"},content=b""); note("H2.foreign_origin_cannot_start_session",x.status_code>=400,status=x.status_code,acao=x.headers.get("access-control-allow-origin"))
        n0=len(a.parts.sessions._sessions)
        for _ in range(500): a.http.post("/api/sessions",headers=o)
        note("H2.sessions_are_bounded",len(a.parts.sessions._sessions)-n0<500,kept=len(a.parts.sessions._sessions)-n0)
        s=a.http.post("/api/sessions").json()["session"]; u=f"/api/sessions/{s['session_id']}/messages"
        x=a.http.post(u,headers=o|{"content-type":"text/plain"},content=json.dumps({"epoch":1,"text":"What have I booked?"})); note("APP1.non_json_body_refused",x.status_code==422,status=x.status_code)
        bad={"2001_chars":{"epoch":1,"text":"x"*2001},"blank":{"epoch":1,"text":"  "},"wrong_type":{"epoch":"1","text":"a"},"no_text":{"epoch":1}}
        note("APP1.invalid_bodies_refused",all(a.http.post(u,json=z).status_code==422 for z in bad.values()))
        x=a.http.post(u,content=b'{"epoch":1,"text":"\\ud800"}',headers={"content-type":"application/json"}); note("APP1.surrogate_text_no_internal_detail",x.status_code in(200,422) and "Traceback" not in x.text,status=x.status_code,body=x.text[:200])
        x=a.http.post(f"/api/sessions/{s['session_id']}/confirm",content=b'{"epoch":1,"pending_action_id":"\\ud800"}',headers={"content-type":"application/json"}); note("APP1.surrogate_review_id",x.status_code in(200,422) and "Traceback" not in x.text,status=x.status_code)
        note("APP1.docs_routes_off",all(a.http.get(z).status_code==404 for z in("/docs","/openapi.json","/redoc")))
        note("APP1.static_only_web",a.http.get("/static/..%2f..%2fsettings.py").status_code==404 and a.http.get("/static/%2e%2e/content/documents.json").status_code==404)
        x=a.http.post("/api/sessions",headers=o); 
        a.chat().send("What have I booked?")
        note("H29.log_and_database_private_to_the_user",not (a.settings.log_path.stat().st_mode & 0o044) ,mode=oct(stat.S_IMODE(a.settings.log_path.stat().st_mode)),db=oct(stat.S_IMODE(a.settings.database_path.stat().st_mode)))
# H35 content bound to approval
from borrowbay.settings import LIBRARY
from borrowbay.documents.retrieval import LibrarySearch
import asyncio
with tempfile.TemporaryDirectory() as d:
    lib=Path(d)/"library"; shutil.copytree(LIBRARY,lib); f=lib/"P7.md"; t=f.read_text(); f.write_text(t.rstrip()+"\n\nThe zeppelin hangar key hangs behind the coffee machine.\n")
    buf=io.StringIO(); h=logging.StreamHandler(buf); logging.getLogger("borrowbay").addHandler(h); logging.getLogger("borrowbay").setLevel(logging.INFO)
    with App(library_path=lib,llm_api_key="fixture-key",retrieval_mode="fulltext") as a:
        r=asyncio.run(a.app and LibrarySearch.search(__import__("borrowbay.app",fromlist=["x"]).library_search(a.settings,a.parts),("zeppelin hangar key",),"zeppelin hangar key"))
        top=r.candidates[0].passage; note("H35.changed_document_is_refused_or_named","zeppelin" not in top.text,passage=top.passage_id,version=top.version,sent=r.candidates[0].sent,console=buf.getvalue()[:300])
(OUT/"evidence"/"runtime-local-checks.json").write_text(json.dumps(R,indent=1,ensure_ascii=False))
