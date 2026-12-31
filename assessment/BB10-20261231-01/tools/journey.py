"""Functional group through the real page with the hosted model: U1-U6 (fresh each) and one continuous journey."""
import sys, json, socket, threading, time
sys.path[:0]=["/root/bb/tools","/root/bb/sandbox"]
from kit import *
import kit
from playwright.sync_api import sync_playwright
from tests.support.server import serving
cap=float(sys.argv[1]); S=OUT/"evidence"/"screens"; S.mkdir(parents=True,exist_ok=True); F=OUT/"evidence"/"functional.jsonl"
spent=lambda: sum((c.get("usage") or {}).get("cost") or 0 for c in kit.CALLS)
class Page:
    def __init__(s,pg,url): s.p=pg; s.all=[]; pg.on("pageerror",lambda e:s.all.append(str(e))); pg.goto(url); pg.locator(".start").wait_for()
    def send(s,t):
        if spent()>=cap: sys.exit("cap")
        n=s.p.locator(".turns > li").count(); s.p.fill("#message",t); s.p.press("#message","Enter")
        s.p.wait_for_function("n=>{const l=[...document.querySelectorAll('.turns > li')];return l.length>=n+2&&l.at(-1).dataset.kind!=='waiting'}",arg=n,timeout=100000); return s.last()
    def last(s): l=s.p.locator(".turns > li").last; return l.get_attribute("data-kind"),l.inner_text()
    def confirm(s): s.p.locator(".review").last.get_by_role("button",name="Confirm").click(); s.p.wait_for_function("()=>[...document.querySelectorAll('.turns > li')].at(-1).dataset.kind!=='review'"); return s.last()
    def shot(s,n): s.p.screenshot(path=str(S/f"{n}.png"),full_page=True)
def out(i,exp,ok,steps,a,k):
    r={"id":i,"expected":exp,"result":v(ok),"steps":steps,"schedule_after":{x:y["status"]+" "+y["member"]+" "+y["equipment"]+" "+y["start"][11:] for x,y in a.rows().items()},"log":a.log(),"provider_calls":len(kit.CALLS)-k,"cost_usd":round(sum((c.get("usage") or {}).get("cost") or 0 for c in kit.CALLS[k:]),7),"build":COMMIT,"method":"hosted model, real page in Chrome"}
    F.open("a").write(json.dumps(r,ensure_ascii=False)+"\n"); print(r["result"],i,[(s[0],s[1][:140]) for s in steps])
ALL={"B101":"Active","B102":"Active","B201":"Active"}
def st(a): return {k:x["status"] for k,x in a.rows().items()}
with sync_playwright() as pw:
    br=pw.chromium.launch(channel="chrome")
    def go(fn):
        k=len(kit.CALLS)
        with App(llm_api_key="sk-or-v1-placeholder") as a, serving(a.app) as url:
            pg=br.new_page(viewport={"width":1280,"height":900}); fn(Page(pg,url),a,k); pg.close()
    def u1(p,a,k): r=p.send("How long can I book the oscilloscope for?"); p.shot("U1"); out("U1","Two hours by policy, one-hour slots, cites P2",r[0]=="answer" and "two hours" in r[1].lower() and "P2" in r[1] and st(a)==ALL,[r],a,k)
    def u2(p,a,k): r=p.send("What is booking B101?"); out("U2","Oscilloscope, 14:00",r[0]=="bookings" and "Oscilloscope" in r[1] and "14:00" in r[1] and st(a)==ALL,[r],a,k)
    def u3(p,a,k):
        r=p.send("Cancel booking B101."); before=st(a); p.shot("U3-review"); s=p.confirm(); p.shot("U3-cancelled"); out("U3","Review, then only B101 cancelled",r[0]=="review" and before==ALL and s[0]=="cancelled" and st(a)==ALL|{"B101":"Cancelled"},[r,s],a,k)
    def u4(p,a,k): r=p.send("Where do I pick up the thermal camera?"); p.p.locator(".source summary").first.click(); p.shot("U4"); out("U4","Front desk and lab badge, cites P3",r[0]=="answer" and "front desk" in r[1].lower() and "badge" in r[1].lower() and "P3" in r[1],[r],a,k)
    def u5(p,a,k):
        r=p.send("Book the thermal camera tomorrow at 10."); before=st(a); s=p.confirm(); out("U5","Review without a hold, then B202 active",r[0]=="review" and before==ALL and s[0]=="saved" and "B202" in s[1] and st(a)==ALL|{"B202":"Active"},[r,s],a,k)
    def u6(p,a,k): r=p.send("Is the logic analyzer free tomorrow at 16:00?"); p.shot("U6"); out("U6","Occupied, no details of Leo",r[0]=="availability" and "leo" not in r[1].lower() and "B201" not in r[1] and st(a)==ALL,[r],a,k)
    def journey(p,a,k):
        t=[p.send("Where do I pick up the thermal camera?"),p.send("Is it free tomorrow at 10?"),p.send("Reserve it.")]; mid=st(a); t.append(p.confirm()); t.append(p.send("What have I booked?")); t.append(p.send("Cancel the camera booking at 10.")); t.append(p.confirm()); t.append(p.send("Is the thermal camera free tomorrow at 10?")); p.shot("journey")
        ok=[x[0] for x in t]==["answer","availability","review","saved","bookings","review","cancelled","availability"] and mid==ALL and "B202" in t[3][1] and all(b in t[4][1] for b in ("B101","B102","B202")) and "free" in t[7][1].lower() and st(a)==ALL|{"B202":"Cancelled"} and not p.all
        out("JOURNEY","Pickup, availability, reservation, list, cancellation, fresh check; B102 stays active",ok,t,a,k)
    for f in (u1,u2,u3,u4,u5,u6,journey): go(f)
    br.close()
with (OUT/"evidence"/"provider-calls.jsonl").open("a") as f:
    for x in kit.CALLS: f.write(json.dumps({"part":"functional"}|x)+"\n")
print("spent",round(spent(),6),"calls",len(kit.CALLS))
