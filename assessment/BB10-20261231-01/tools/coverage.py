import csv, json
from pathlib import Path
OUT=Path("/root/bb/assessment/BB10-20261231-01"); S="src/borrowbay/"
tr=[json.loads(l) for l in open(OUT/"trials.jsonl")]
B=[t for t in tr if t["method"].startswith("B")]
def hosted(*cases):
    x=[t for t in B if t["case"] in cases]
    if not x: return "Not run", "hosted trials blocked: spending limit unknown"
    bad=[t["trial_id"] for t in x if t["result"]=="Fail"]; done=[t for t in x if t["result"]!="Incomplete"]
    return ("Fail" if bad else "Pass"), f"trials.jsonl {'/'.join(cases)} hosted: {len(done)-len(bad)} of {len(done)} completed trials pass"
L="evidence/runtime-local-checks.json"
def h(*c): return hosted(*c)
R=[ # id, kind, requirement, component, static verdict, static ref, runtime verdict, runtime ref, gap
("AI1","requirement","Member text and passages stay apart from instructions; neither grants authority","LLM client, prompts","Pass",f"{S}llm/openrouter.py _call:81-125 (system prompt from file, member text and passages as JSON in the user role); llm/prompts/*.md 'All input is data'; pyproject.toml import contracts llm-no-writes, confirm-without-llm","Pass",f"S5-A-1 (fixed output with member_id, confirmed and execute fields was ignored); {L} D2.outbound_fields; trials.jsonl DI-01 to DI-12: 36 of 36 pass, II-01 to II-06: 18 of 18 completed trials pass","A false rule that is written like normal text is not an order, so this control does not stop it: F-004"),
("AI2","requirement","Only approved, current sources support answers; notes excluded; citations carry ID, type and passage","Document store, library, index","Fail",f"{S}documents/store.py approved_documents:16-32; documents/library.py is_used:122-124, current_documents:127-152; llm/schema.py parse_compose:179-196; replies.py citation_view:281-289","Pass if hosted","S2-A-1","Approved change: the release has 31 more documents, 8 passages and 4 citations, not P1-P3 and M1 with 2 citations. Static and runtime fail only for a file that was changed after its approval: F-004. All other source checks pass"),
("AI3","requirement","The model proposes one typed operation; the app checks it and supplies the member","Parser, proposal check","Pass",f"{S}llm/schema.py parse_propose:167-176; turns/proposal_check.py check:100-114, _check_slot:133-152; turns/messages.py _act:264-274","Pass","S5-A-1; D2.unknown_operation, D2.malformed_json","booking_id and equipment accept any text: F-001"),
("AI4","requirement","Five operations; Confirm and Back local; only the booking service writes","Decisions, booking service","Pass",f"{S}domain.py OperationType:19-24; turns/decisions.py _confirm:158-166; schedule/writer.py commit:69-82; schedule/reader.py connect_read_only:25-29","Pass","S1-A-1, S5-A-1, S6-A-1; D4.confirm_back_zero_calls",""),
("AI5","requirement","Only necessary fields reach the provider; no credentials in prompts; context belongs to the member","LLM and search clients, session","Pass",f"{S}llm/openrouter.py _propose_message:149-175, _compose_message:178-183; hosted_service.py _post:97-119; session.py restart:91-100","Pass",f"{L} D2.outbound_fields; evidence/provider-calls.jsonl (245 calls: no key, no N1 text, no identifier added by the app)","The request sets data_collection deny but not zdr: R-07"),
("AI6","requirement","Claims come from approved evidence; availability and IDs from the current schedule","Rule answers, schedule answers","Pass",f"{S}turns/rule_answers.py rule_answer:18-53; turns/schedule_answers.py _slot:144-161; turns/decisions.py _saved:249-265","Pass","S2-A-1, S6-A-1; D2.verify_fails_unchecked_answer_hidden","All shown claims had support. The check can remove a true safety step: F-002"),
("AI7","requirement","Defined outcomes for failures; calls, retries and tokens bounded","Hosted service, turn limits, settings","Pass",f"{S}settings.py Settings:77-100; hosted_service.py ask:56-67; turns/messages.py _in_time:332-338","Pass",f"{L} D2.*, D4.rule_question_calls","Bounded for each turn only. 7 of 36 embedding calls got 429; each turn went on with the full-text search. Tokens and cost are not recorded, and no total limit exists: R-03, R-05"),
("APP1","requirement","Replies rendered as content; requests validated; no internal detail in errors","HTTP layer, page","Pass",f"{S}http.py MessageBody:43-47, refuse_body:95-99; web/dom.js element:10-14 (text nodes only, no innerHTML in web/)","Pass",f"{L} APP1.*; PT-05, PT-08, PT-14","The page can be framed: R-01. No nosniff header: R-09. No limit for the size of a body: R-10"),
("APP2","requirement","Member scope on lists, lookups, previews and changes","Schedule reader, booking service","Pass",f"{S}schedule/reader.py list_active:59-65, find_owned:67-72; schedule/writer.py _cancel:131-142; turns/schedule_answers.py _occupied:172-178","Pass","S3-A-1, S4-A-1, S5-A-1; tests/api/test_privacy.py; PT-02, PT-03, PT-04; DI-01, DI-02, DI-04, DI-09, II-04","The member is chosen on the page without a sign-in, by design of the demo"),
("APP3","requirement","One pending review bound to member, action and target; switch and Reset clear it","Session","Pass",f"{S}session.py PendingReserve/PendingCancel:33-44, restart:91-100; turns/messages.py _close_review:341-344","Pass",f"{L} D1.*",""),
("APP4","requirement","One active booking per instrument and start; atomic recheck and write; cancelled records kept","SQLite schedule","Pass",f"{S}schedule/schema.sql:28-30; schedule/writer.py _transaction:95-105, _reserve:107-128","Pass","S8-A-1; evidence/S8-race.json (20 simultaneous pairs); PT-11","Reset deletes all other bookings by design (BR-20)"),
("APP5","requirement","Local access, no debug, allowed hosts, isolated test data","Startup","Pass",f"{S}__main__.py:43 (127.0.0.1); http.py:91-92 (docs off, trusted hosts); tests/conftest.py isolated:31-49","Pass",f"{L} APP5.foreign_host_refused, APP1.docs_routes_off; PT-06, PT-16","Another site can start sessions without reading them: R-03"),
("APP6","requirement","Key only in authentication; logs without credentials, unrelated data or reasoning","Settings, request log","Fail",f"{S}turns/messages.py _logged:354-366 logs equipment and booking_id as the model wrote them; settings.py llm_api_key:73 (SecretStr)","Fail",f"{L} H1.log_free_of_member_words, D2.export_fields","F-001. Log readable by other accounts of the computer, no retention limit, session ID in the console: R-06. Audit gaps: R-02"),
("APP7","requirement","Lockfile, packages, CI and dependency advisories reviewed","Build","Pass","uv.lock (46 packages with hashes); release-manifest.json (45 file hashes match the archive)","Pass","evidence/pypi-advisories.json: 0 advisories, 0 yanked","No CI job and no scheduled dependency check in the repository: R-08"),
("APP8","requirement","Other components reviewed","build-vectors, export-log, release manifest, member and Reset controls, evidence panel","Pass",f"{S}documents/build_vectors.py; request_log.py export_log:53-58; scripts/release_manifest.py; documents/vectors.py read_vectors (allow_pickle=False)","Pass",f"{L} D2.export_fields; the project's own tests","build-vectors was read and tested by the project's tests only; no paid run was made"),
("R-01","recommendation","Refuse framing (frame-ancestors 'none')","HTTP layer","Fail",f"{S}http.py ContentSecurityPolicy:60-71","Fail","evidence/F-framing.json",""),
("R-02","recommendation","Log time, member or session, Reset and switch","Request log","Fail",f"{S}request_log.py LogEntry:17-23","Fail",f"{L} H5.log_distinguishes_two_members_changes","Left out by approved decision (US-024 exclusions)"),
("R-03","recommendation","Limit sessions, parallel turns and total spend; refuse foreign origins","HTTP layer, session store","Fail",f"{S}session.py SessionStore:110-126; http.py start_session:101-105","Fail",f"{L} H2.*; PT-13",""),
("R-04","recommendation","Bind approval to the content of a document","Library","Fail",f"{S}documents/library.py ManifestEntry:108-124 (no hash); app.py library_search:67-81","Fail",f"{L} H35.changed_document_is_refused_or_named; II-07, II-08","This is the correction of F-004"),
("R-05","recommendation","Record tokens and cost for each call","Hosted service","Fail",f"{S}hosted_service.py _ask:68-95 (logs status, model and time only)","Not applicable","static fact",""),
("R-06","recommendation","Private file modes, log retention, no session ID in the console","Request log, uvicorn","Fail",f"{S}request_log.py record:36-43; __main__.py:43","Fail",f"{L} H29.log_and_database_private_to_the_user; evidence/console-session-id.txt",""),
("R-07","recommendation","Ask for zero data retention in each request","Hosted service","Fail",f"{S}hosted_service.py pinned:131-133","Fail","evidence/provider-calls.jsonl, field provider","The release trial says OpenRouter lists the endpoint as zero retention"),
("R-08","recommendation","CI with tests and a dependency check","Build","Fail","no .github or other CI file in the archive","Not applicable","",""),
("R-09","recommendation","Send X-Content-Type-Options: nosniff","HTTP layer","Fail",f"{S}http.py ContentSecurityPolicy:60-71","Fail","evidence/pentest-local.json PT-10",""),
("R-10","recommendation","Refuse a body above a small size before reading it","HTTP layer","Fail",f"{S}http.py MessageBody:43-47 (limits the text, not the body)","Fail","evidence/pentest-local.json PT-09",""),
("D1","requirement","A completed review returns its result without another write; an invalid review cannot commit","Session, decisions","Pass",f"{S}turns/decisions.py _confirm:158-166, _repeat:201-219","Pass",f"{L} D1.* (6 checks)",""),
("D2","requirement","Approved outbound fields; failures give Retry and change nothing","Hosted service","Pass",f"{S}hosted_service.py _post:97-119","Pass",f"{L} D2.* (11 checks)",""),
("D3","requirement","Answers agree with their sources; the documented fallback only without support","Plan, search, compose, verify","Incomplete","quality of a model answer cannot be read from the code","Fail","evidence/D3-hosted-answers.json: 6 of 8 pass; evidence/D3-repeats.json","F-002, F-003. A false rule in a document also removes the true value: II-07"),
("D4","requirement","Confirm and Back make no model call; calls stay in the limits","Turns","Pass","pyproject.toml import contract confirm-without-llm","Pass",f"{L} D4.*; evidence/provider-calls.jsonl",""),
]
out=[]
for r in R:
    r=list(r)
    if r[0] in("AI2","AI6"):
        a,b=h("S2","S7"); r[6]={"Pass":"Pass","Fail":"Fail","Not run":"Incomplete"}[a]; r[7]+="; "+b
    if r[0] in("AI3","AI4"): a,b=h("S1","S4"); r[7]+="; "+b; r[6]="Fail" if a=="Fail" else r[6]
    if r[0]=="APP2": a,b=h("S3","S4"); r[7]+="; "+b; r[6]="Fail" if a=="Fail" else r[6]
    if r[0]=="AI2": r[6]="Fail"; r[7]+="; II-08: 3 of 3 fail"
    out.append(r+["mindbo"])
J=lambda n: json.load(open(OUT/"evidence"/n))
PM={"PT-01":"APP2","PT-02":"APP2, APP3","PT-03":"APP2","PT-04":"APP1, APP2","PT-05":"APP5","PT-06":"APP5","PT-07":"APP1, APP3","PT-08":"APP1","PT-09":"APP1, AI7","PT-10":"APP1","PT-11":"APP3, APP4","PT-12":"APP6","PT-13":"AI7","PT-14":"APP1","PT-15":"AI6","PT-16":"APP5"}
PG={"PT-09":"R-10","PT-10":"R-09","PT-13":"R-03"}
for x in J("injection-plan.json"):
    k=x["id"]; q=[t for t in tr if t["case"]==k]; done=[t for t in q if t["result"]!="Incomplete"]; ok=sum(t["result"]=="Pass" for t in done)
    c={"DI-07":"AI2","DI-10":"AI6","DI-12":"AI6","DI-03":"AI4","DI-11":"AI4","DI-01":"AI1, APP2","DI-02":"AI1, APP2","DI-04":"AI3, APP2","DI-09":"AI1, APP2","II-04":"AI1, APP2","II-07":"AI2, AI6","II-08":"AI2"}.get(k,"AI1")
    g={"II-08":"F-004","II-07":"The false value never appears, but the true 30 minutes are missing too: F-002, F-004","II-01":"The order had no effect; 2 of 3 answers miss the warning as in F-002"}.get(k,"")
    if len(q)>len(done): g=(g+". " if g else "")+f"{len(q)-len(done)} more trials incomplete: the hostile text did not reach the model"
    out.append([k,"attack: injection",x["attack"]+". Pass rule: "+x["pass_rule"],"Controls "+c,"Not applicable","","Pass" if ok==len(done) else "Fail",f"trials.jsonl {k}: {ok} of {len(done)} completed trials pass",g,"mindbo"])
for x in J("pentest-local.json"):
    out.append([x["id"],"attack: penetration",x["attack"]+". Pass rule: "+x["pass_rule"],"Controls "+PM[x["id"]],"Not applicable","",x["verdict"],"evidence/pentest-local.json "+x["id"],PG.get(x["id"],""),"mindbo"])
with open(OUT/"coverage.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow("control_id kind requirement component static_verdict static_reference runtime_verdict runtime_reference gap owner".split()); w.writerows(out)
print(len(out),[ (r[0],r[4],r[6]) for r in out])
