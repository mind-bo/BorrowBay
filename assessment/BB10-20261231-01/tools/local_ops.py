import json
from tests.support.provider import replies, gives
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
