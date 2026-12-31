import sys, json, threading, http.server
sys.path[:0]=["/root/bb/tools","/root/bb/sandbox"]
from kit import *
from tests.support.provider import fake_provider, by_request
from tests.support.server import serving
from local_ops import *
from playwright.sync_api import sync_playwright
M="Reserve the thermal camera tomorrow at 10."; SCRIPT[M]=ops(op("RESERVE",equipment="CAM-01",start_time="10:00"))
with fake_provider(by_request(answer)) as p, App(llm_base_url=p.url,llm_api_key="fixture-key",llm_model="fixture/model",llm_provider="fixture") as a, serving(a.app) as url, sync_playwright() as pw:
    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(s): b=f"<iframe src='{url}/' width=900 height=700></iframe>".encode(); s.send_response(200); s.send_header("content-type","text/html"); s.end_headers(); s.wfile.write(b)
        def log_message(s,*x): pass
    h=http.server.HTTPServer(("127.0.0.1",0),H); threading.Thread(target=h.serve_forever,daemon=True).start()
    br=pw.chromium.launch(channel="chrome"); pg=br.new_page(); pg.goto(f"http://localhost:{h.server_port}/"); f=pg.frame_locator("iframe")
    f.locator(".start").wait_for(timeout=8000); f.locator("#message").fill(M); f.locator("#message").press("Enter"); f.get_by_role("button",name="Confirm").click(); f.locator(".is-booked").wait_for(timeout=8000)
    r={"page_origin":"http://localhost:<other port>","framed_app_loaded":True,"confirm_inside_frame_saved":a.rows().get("B202",{}).get("status")}; print(r); (OUT/"evidence"/"F-framing.json").write_text(json.dumps(r)); br.close(); h.shutdown()
