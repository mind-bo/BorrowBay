import json,re,subprocess,sys,tomllib,urllib.request
lock=tomllib.load(open(sys.argv[1],'rb'))
pk=[(p['name'],p['version']) for p in lock['package'] if p['source'].get('registry')]
q={"queries":[{"package":{"name":n,"ecosystem":"PyPI"},"version":v} for n,v in pk]}
r=urllib.request.Request("https://api.osv.dev/v1/querybatch",json.dumps(q).encode(),{"Content-Type":"application/json"})
res=json.load(urllib.request.urlopen(r,timeout=60))["results"]
out=[{"name":n,"version":v,"vulns":[x["id"] for x in (a.get("vulns") or [])]} for (n,v),a in zip(pk,res)]
print(len(out),"packages;",sum(bool(o["vulns"]) for o in out),"with advisories")
for o in out:
    if o["vulns"]: print(o)
json.dump(out,open(sys.argv[2],'w'),indent=1)
