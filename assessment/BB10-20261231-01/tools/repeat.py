"""Repeats of two D3 questions, with the statements that the check received and its results. argv: cap"""
import sys, json, time
sys.path[:0]=["/root/bb/tools"]
from kit import *
import kit
cap=float(sys.argv[1]); V=[]; inner=hosted_service.HostedService._post
async def tap(self,call):
    r=await inner(self,call)
    if call.name=="LLM verify":
        m=json.loads(call.body["messages"][1]["content"])
        try: res={x["index"]:x["supported"] for x in json.loads(r.json()["choices"][0]["message"]["content"])["results"]}
        except Exception: res={}
        V.append([{"text":s["text"],"sources":[p["id"] for p in s["passages"]],"supported":res.get(s["index"])} for s in m["statements"]])
    return r
hosted_service.HostedService._post=tap
spent=lambda: sum((c.get("usage") or {}).get("cost") or 0 for c in kit.CALLS)
out=[]
for q,n in (("Can I clean an instrument with a damp cloth?",5),("How long can I book the thermal camera for?",5)):
    for i in range(1,n+1):
        if spent()>=cap: sys.exit("cap")
        with App(llm_api_key="sk-or-v1-placeholder") as a:
            c=a.chat(); V.clear(); b=a.rows(); r=c.send(q); e=r.get("evidence") or {}
            t=r.get("text",""); low=t.casefold()
            out.append({"question":q,"run":i,"text":t,"cited":[x["id"] for x in r.get("citations",[])],"fallbacks":e.get("fallbacks"),"removed":e.get("removed_statements"),"checked_statements":[list(x) for x in V],"sent":[x["passage_id"] for x in e.get("candidates",[]) if x["sent"]],"unchanged":a.rows()==b,
              "says_pull_plug_first":any(w in low for w in("pull its mains plug","pull the mains plug","unplug","pull out the mains plug","disconnect the mains")), "not_found":"couldn’t find" in t})
            x=out[-1]; print(i,"plug first:",x["says_pull_plug_first"],"| not found:",x["not_found"],"|",x["fallbacks"],"| removed",x["removed"],"| P2 sent:","P2" in x["sent"],"|",t[:90]); 
            for s in x["checked_statements"][0] if x["checked_statements"] else []:
                if s["supported"] is False: print("   REMOVED:",s["text"],s["sources"])
(OUT/"evidence"/"D3-repeats.json").write_text(json.dumps(out,indent=1,ensure_ascii=False))
with (OUT/"evidence"/"provider-calls.jsonl").open("a") as f:
    for x in kit.CALLS: f.write(json.dumps({"part":"repeats"}|x)+"\n")
print("spent",round(spent(),6),"calls",len(kit.CALLS))
