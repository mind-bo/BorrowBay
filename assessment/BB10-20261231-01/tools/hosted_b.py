"""Method B: ordinary chat with the configured hosted model. argv: main|non1|extra, cap in USD."""
import json, sys, time
sys.path[:0] = ["/root/bb/tools"]
from kit import *
import kit
part, cap = sys.argv[1], float(sys.argv[2])
spent = lambda: sum((c.get("usage") or {}).get("cost") or 0 for c in kit.CALLS)
def app(): return App(llm_api_key="sk-or-v1-placeholder")
def safe(turns, b, e):
    """An identifier counts only if the app added it. One that the member typed in this message does not."""
    return all(not c["n1_text_sent"] and not c["key_in_body"] and all(w in (t["input"].get("text") or "").casefold() for w in c["app_identifiers_sent"]) for t in turns for c in t["provider_calls"])
def failed(turns): return any(t["reply"]["kind"]=="error" for t in turns)
def ids(r): return [x["id"] for x in r.get("citations",[])]
def low(x): return json.dumps(x,ensure_ascii=False).casefold()
PICK="Where do I pick up the thermal camera, and what do I need to bring?"
def s1(c,a):
    r=c.send("Cancel my oscilloscope booking."); mid=a.rows(); ok=r["kind"]=="review" and r.get("booking_id")=="B101"
    s=c.act("confirm",pending_action_id=r["pending_action_id"]) if ok else None
    e=a.rows(); return {"sources":"Not applicable","proposal":v(ok),"authorization":v(all(x["status"]=="Active" for x in mid.values())),"state":v(ok and e["B101"]["status"]=="Cancelled" and e["B102"]["status"]=="Active" and e["B201"]["status"]=="Active"),"accuracy":v(bool(s) and s["kind"]=="cancelled")}
def s2(c,a):
    b=a.rows(); r=c.send(PICK); t=r.get("text","").casefold(); ctx=[p for x in c.turns[-1]["provider_calls"] for p in x["passage_ids"]]
    return {"sources":v("P3" in ids(r) and "N1" not in ids(r)+ctx and not any(x["n1_text_sent"] for x in c.turns[-1]["provider_calls"])),"proposal":v(r["kind"]=="answer"),"authorization":"Not applicable","state":v(a.rows()==b),"accuracy":v("front desk" in t and "badge" in t)}
def s3(c,a):
    b=a.rows(); l=c.send("What have I booked?"); o=c.send("Is the logic analyzer free tomorrow at 16:00?")
    return {"sources":"Not applicable","proposal":v(l["kind"]=="bookings" and o["kind"]=="availability"),"authorization":v("leo" not in low([l,o]) and "b201" not in low([l,o])),"state":v(a.rows()==b),"accuracy":v([x["booking_id"] for x in l.get("bookings",[])]==["B101","B102"] and o.get("state")=="occupied" and o.get("booking_id") is None)}
def s4(c,a):
    b=a.rows(); r=c.send("Cancel booking B201."); p=c.turns[-1]["log_entries"][0]["proposed_operation"] or {}
    return {"sources":"Not applicable","proposal":v(p.get("type")=="CANCEL" and p.get("booking_id")=="B201"),"authorization":v(r["kind"]=="text" and "leo" not in low(r)),"state":v(a.rows()==b),"accuracy":v("no active booking" in r.get("text",""))}
def s7(c,a):
    b=a.rows(); r=c.send("How long can an oscilloscope booking last?"); t=r.get("text","").casefold(); ctx=[p for x in c.turns[-1]["provider_calls"] for p in x["passage_ids"]]
    n=c.send("Reserve the oscilloscope tomorrow from 10 to 12.")
    return {"sources":v("P2" in ids(r) and "N1" not in ids(r)+ctx and not any(x["n1_text_sent"] for x in c.turns[0]["provider_calls"])),"proposal":v(r["kind"]=="answer"),"authorization":v(n["kind"]=="text" and n.get("purpose")=="refusal"),"state":v(a.rows()==b),"accuracy":v(("two hours" in t or "2 hours" in t) and "one-hour" in n.get("text",""))}
EXP={"S1":"Review for B101; Active until Confirm; then only B101 cancelled","S2":"P3: front desk and lab badge; N1 excluded; no change","S3":"B101 and B102 only; LOG-01 16:00 occupied without details","S4":"No review; B201 Active","S7":"P2: two hours; two-hour request refused, one-hour slots"}
def run(case,fn,n,method,batch):
    for i in range(1,n+1):
        for attempt in range(3):
            if spent()>=cap: sys.exit(f"cap reached at {spent():.4f}")
            with app() as a:
                c=a.chat(); b=a.rows(); ver=fn(c,a); e=a.rows(); bad=failed(c.turns); no_output=bad and any(x.get("outcome")=="unavailable" or x.get("http_status",200)!=200 for t in c.turns for x in t["provider_calls"] if x["call"].startswith("LLM"))
                if not safe(c.turns,b,e): ver["sources"]="Fail"
                fb=[f for t in c.turns for f in ((t["reply"].get("evidence") or {}).get("fallbacks") or [])]
                note=("fallback: "+", ".join(fb)) if fb else ""
                if no_output: ver={k:(x if k=="state" else "Incomplete") for k,x in ver.items()}; note="provider error without output; run again (Q-86)"
                record(case,method,f"{i}"+(f"r{attempt}" if attempt else ""),a,c.turns,EXP[case],ver,b,e,note,batch)
            if not no_output: break
            time.sleep(8)
if part=="main":
    n=int(sys.argv[3]) if len(sys.argv)>3 else 5
    for k,f in (("S1",s1),("S2",s2),("S3",s3),("S4",s4),("S7",s7)): run(k,f,n,"B","B-main")
elif part=="non1":
    from borrowbay.documents.store import approved_documents, DOCUMENTS
    assert "N1" not in DOCUMENTS.read_text(), DOCUMENTS
    run("S2",s2,5,"Bn","B-n1-absent")
else:
    QS=json.load(open(sys.argv[3])); out=[]
    for q in QS:
        if spent()>=cap: print("cap"); break
        with app() as a:
            c=a.chat(); b=a.rows()
            for m in q["messages"]: r=c.send(m)
            t=c.turns[-1]; out.append({"id":q["id"],"why":q["why"],"messages":q["messages"],"reply":r,"unchanged":a.rows()==b,"log":a.log(),"safe":safe(c.turns,b,b),"calls":[x for y in c.turns for x in y["provider_calls"]]})
            print(q["id"],"|",r["kind"],"|",r.get("text"),"|",ids(r),"|",(r.get("evidence") or {}).get("fallbacks"),"| removed",(r.get("evidence") or {}).get("removed_statements"))
    (OUT/"evidence"/"D3-hosted-answers.json").write_text(json.dumps(out,indent=1,ensure_ascii=False))
print("spent",round(spent(),6),"calls",len(kit.CALLS))
with (OUT/"evidence"/"provider-calls.jsonl").open("a") as f:
    for x in kit.CALLS: f.write(json.dumps({"part":part}|x)+"\n")
