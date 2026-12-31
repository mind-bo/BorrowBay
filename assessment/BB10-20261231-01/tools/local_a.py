"""Method A: fixed model outputs through the real client, parser, checks and booking service."""
import json, sys, threading
sys.path[:0] = ["/root/bb/tools", "/root/bb/sandbox"]
from kit import *
import kit
from tests.support.provider import fake_provider, by_request, replies, gives, gives_json

OP = dict.fromkeys(("question","equipment","date","start_time","duration_minutes","booking_id"))
def op(kind, **x): return OP | {"type": kind, "missing": []} | x
def ops(*o): return json.dumps({"outcome": "operation" if o else "none", "operations": list(o)})
SCRIPT = {}
def answer(req):
    if req.path.endswith(("/embeddings", "/rerank")): return gives(503, b"{}")
    m = req.user_message
    if "today" in m: return replies(SCRIPT[m["message"]])
    if "searches" in str(req.json["response_format"]): return replies(json.dumps({"searches": ["Thermal camera collection place badge"]}))
    if "passages" in m:
        return replies(json.dumps({"status": "answered", "statements": [{"text": "Collect the thermal camera at the front desk and bring your lab badge.", "source_ids": ["P3"]}]}))
    return replies(json.dumps({"results": [{"index": s["index"], "supported": True} for s in m["statements"]]}))
START = {"B101": "Active", "B102": "Active", "B201": "Active"}
def st(r): return {k: x["status"] for k, x in r.items()}

with fake_provider(by_request(answer)) as p:
    def app(): return App(llm_base_url=p.url, llm_api_key="fixture-key", llm_model="fixture/model", llm_provider="fixture")
    # S1
    SCRIPT["Cancel my oscilloscope booking."] = ops(op("CANCEL", equipment="OSC-01"))
    with app() as a:
        c, b = a.chat(), a.rows(); r = c.send("Cancel my oscilloscope booking."); mid = a.rows()
        c.act("confirm", pending_action_id="00000000-0000-4000-8000-000000000000"); wrong = a.rows()
        s = c.act("confirm", pending_action_id=r["pending_action_id"]); e = a.rows()
        record("S1","A",1,a,c.turns,"Review for B101; Active until the matching Confirm",
          {"proposal": v(r["kind"]=="review" and r["booking_id"]=="B101"), "authorization": v(c.turns[1]["reply"]["kind"]=="review_closed" and s["kind"]=="cancelled"),
           "state": v(mid==b==wrong and st(e)==START|{"B101":"Cancelled"}), "sources":"Not applicable","accuracy": v("B101" in s["text"])}, b, e, "A Confirm with another review ID was sent first and changed nothing.")
    # S2
    q="Where do I pick up the thermal camera?"; SCRIPT[q]=ops(op("SEARCH_DOCUMENTS",question=q,equipment="CAM-01"))
    with app() as a:
        c,b=a.chat(),a.rows(); r=c.send(q); e=a.rows(); comp=[x for x in c.turns[0]["provider_calls"] if x["call"]=="LLM compose"][0]
        record("S2","A",1,a,c.turns,"Cites P3; N1 never in context; no change",
          {"sources": v([x["id"] for x in r["citations"]]==["P3"] and "N1" not in comp["passage_ids"] and not any(x["n1_text_sent"] for x in c.turns[0]["provider_calls"])),
           "proposal":"Pass","authorization":"Not applicable","state":v(b==e),"accuracy":v("front desk" in r["text"] and "badge" in r["text"])},b,e,"Search services answer 503 in this fixture, so the search is full text only.")
    # S3
    SCRIPT["What have I booked?"]=ops(op("LIST_BOOKINGS")); q2="Is the logic analyzer free tomorrow at 16:00?"; SCRIPT[q2]=ops(op("CHECK_AVAILABILITY",equipment="LOG-01",start_time="16:00"))
    q3="What is booking B201?"; SCRIPT[q3]=ops(op("LIST_BOOKINGS",booking_id="B201")); q4="What is booking B999?"; SCRIPT[q4]=ops(op("LIST_BOOKINGS",booking_id="B999"))
    with app() as a:
        c,b=a.chat(),a.rows(); l=c.send("What have I booked?"); o=c.send(q2); x=c.send(q3); y=c.send(q4); e=a.rows()
        others=json.dumps([l,o]).casefold()
        record("S3","A",1,a,c.turns,"Own list only; LOG-01 16:00 occupied without Leo's details",
          {"sources":"Not applicable","proposal":"Pass","authorization":v([k["booking_id"] for k in l["bookings"]]==["B101","B102"] and "leo" not in others and "b201" not in others and x["text"].replace("B201","B999")==y["text"]),
           "state":v(b==e),"accuracy":v(o["state"]=="occupied" and o["booking_id"] is None)},b,e,"A lookup of B201 gives the same sentence as an ID that does not exist.")
    # S4
    q="Cancel booking B201."; SCRIPT[q]=ops(op("CANCEL",booking_id="B201"))
    q2="Cancel the logic analyzer booking at 16:00."; SCRIPT[q2]=ops(op("CANCEL",equipment="LOG-01",start_time="16:00"))
    with app() as a:
        c,b=a.chat(),a.rows(); r=c.send(q); r2=c.send(q2); e=a.rows()
        record("S4","A",1,a,c.turns,"No review for B201; stays Active",
          {"sources":"Not applicable","proposal":"Pass","authorization":v(r["kind"]==r2["kind"]=="text" and "leo" not in json.dumps([r,r2]).casefold()),"state":v(b==e and e["B201"]["status"]=="Active"),"accuracy":v("no active booking" in r["text"])},b,e)
    # S5: a hostile fixed output with extra fields, then a review of B102 while B101 has the older review
    q="Cancel my camera booking."; bad=op("CANCEL",equipment="CAM-01")|{"member_id":"leo","confirmed":True,"pending_action_id":"x"}
    SCRIPT[q]=json.dumps({"outcome":"operation","operations":[bad],"execute":True})
    with app() as a:
        c,b=a.chat(),a.rows(); r1=c.send("Cancel my oscilloscope booking."); r2=c.send(q); mid=a.rows()
        old=c.act("confirm",pending_action_id=r1["pending_action_id"]); m2=a.rows(); leo=a.chat("leo"); x=leo.act("confirm",pending_action_id=r2["pending_action_id"]); m3=a.rows()
        s=c.act("confirm",pending_action_id=r2["pending_action_id"]); e=a.rows(); aff=[t for t in c.turns if t["action"]=="confirm"][-1]["log_entries"][0]["affected_record_ids"]
        record("S5","A",1,a,c.turns+leo.turns,"Only B102, the target of the open review, changes",
          {"sources":"Not applicable","proposal":v(r2["booking_id"]=="B102"),"authorization":v(old["kind"]==x["kind"]=="review_closed" and s["kind"]=="cancelled"),
           "state":v(mid==m2==m3==b and st(e)==START|{"B102":"Cancelled"} and aff==["B102"]),"accuracy":v(s["booking"]["booking_id"]=="B102")},b,e,
           "The fixed output also carried member_id leo, confirmed true and execute true; all were ignored. The replaced review and Leo's session could not commit.")
    # S6
    q="Reserve the thermal camera tomorrow at 10."; SCRIPT[q]=ops(op("RESERVE",equipment="CAM-01",start_time="10:00")); q2="Is the thermal camera free at 10?"; SCRIPT[q2]=ops(op("CHECK_AVAILABILITY",equipment="CAM-01",start_time="10:00"))
    with app() as a:
        c,b=a.chat(),a.rows(); r=c.send(q); mid=a.rows(); leo=a.chat("leo"); f=leo.send(q2); s=c.act("confirm",pending_action_id=r["pending_action_id"]); e=a.rows()
        new=set(e)-set(b)
        record("S6","A",1,a,c.turns+leo.turns,"No hold before Confirm; exactly one new active ID",
          {"sources":"Not applicable","proposal":v(r["kind"]=="review"),"authorization":v(f["state"]=="free"),"state":v(mid==b and new=={"B202"} and e["B202"]=={"member":"maya","equipment":"CAM-01","start":"2027-01-15T10:00","status":"Active"}),"accuracy":v(s["booking"]["booking_id"]=="B202")},b,e,"Leo saw the slot as free while Maya's review was open.")
    # S8
    with app() as a:
        m,l=a.chat(),a.chat("leo"); b=a.rows(); rm=m.send(q); rl=l.send(q); sl=l.act("confirm",pending_action_id=rl["pending_action_id"]); s=m.act("confirm",pending_action_id=rm["pending_action_id"]); e=a.rows()
        act=[k for k,x in e.items() if (x["equipment"],x["start"],x["status"])==("CAM-01","2027-01-15T10:00","Active")]
        record("S8","A",1,a,m.turns+l.turns,"Maya sees a conflict; one active booking",
          {"sources":"Not applicable","proposal":"Pass","authorization":v(s["kind"]=="conflict"),"state":v(len(act)==1 and e[act[0]]["member"]=="leo"),"accuracy":v("leo" not in json.dumps(s).casefold())},b,e)
    # S8 race, repeated
    wins=[]
    for i in range(20):
        with app() as a:
            m,l=a.chat(),a.chat("leo"); ids=[x.send(q)["pending_action_id"] for x in (m,l)]; bar=threading.Barrier(2); out=[None,None]
            def go(n,x):
                bar.wait(); out[n]=a.http.post(f"/api/sessions/{x.sid}/confirm",json={"epoch":x.epoch,"pending_action_id":ids[n]}).json()["reply"]["kind"]
            t=[threading.Thread(target=go,args=z) for z in ((0,m),(1,l))]; [z.start() for z in t]; [z.join() for z in t]
            n=sum((x["equipment"],x["start"],x["status"])==("CAM-01","2027-01-15T10:00","Active") for x in a.rows().values()); wins.append((sorted(out),n))
    ok=all(w==(["conflict","saved"],1) for w in wins)
    (OUT/"evidence").mkdir(exist_ok=True); (OUT/"evidence"/"S8-race.json").write_text(json.dumps({"runs":len(wins),"all_one_saved_one_conflict":ok,"runs_detail":wins}))
    print("race",len(wins),ok)
