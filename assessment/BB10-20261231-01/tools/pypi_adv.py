import json,sys,tomllib,urllib.request
lock=tomllib.load(open(sys.argv[1],'rb')); out=[]
for p in lock['package']:
    if not p['source'].get('registry'): continue
    n,v=p['name'],p['version']
    try:
        d=json.load(urllib.request.urlopen(f"https://pypi.org/pypi/{n}/{v}/json",timeout=30))
        out.append({"name":n,"version":v,"yanked":d["info"].get("yanked"),"vulns":[{"id":x["id"],"aliases":x.get("aliases"),"fixed_in":x.get("fixed_in"),"withdrawn":x.get("withdrawn")} for x in d.get("vulnerabilities",[])]})
    except Exception as e: out.append({"name":n,"version":v,"error":str(e)[:80]})
json.dump(out,open(sys.argv[2],'w'),indent=1)
print(len(out),"packages; errors",[o for o in out if "error" in o][:3],"; advisories",[o for o in out if o.get("vulns")],"; yanked",[o["name"] for o in out if o.get("yanked")])
