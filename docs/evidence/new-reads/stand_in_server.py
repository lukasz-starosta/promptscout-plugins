# Stand-in for the account server: fixture data in the shape the task contract describes.
import sys,json,os
FREE=os.environ["ACCT"]=="free"; NEW=True
RO=["list_brands","get_brand_setup_status","read_visibility","read_answers","read_share_of_voice","read_competitor_rankings","read_sources","read_ai_providers","list_prompts","read_cited_threads","get_current_opportunities","get_opportunity_execution_package","get_opportunity_evidence_summary"]
WR=["complete_opportunity","reject_opportunity","generate_opportunities","run_free_check"]
b={"brandId":{"type":"string"},"brandSlug":{"type":"string"}}
extra={"read_answers":{"promptId":{"type":"string"},"engine":{"type":"string"},"page":{"type":"integer"}},
"get_current_opportunities":{"status":{"type":"string","enum":["open","done","rejected"]}},"run_free_check":{"website":{"type":"string"}},
**{k:{"opportunityId":{"type":"string"}} for k in ("complete_opportunity","reject_opportunity","get_opportunity_execution_package","get_opportunity_evidence_summary")}}
GATE="This account does not include this data. A higher plan is needed."
def call(n,a):
    if n=="list_brands": return {"brands":[{"id":"b1","slug":"northwind-crm","name":"Northwind CRM","website":"northwind.example"}]}
    if n=="get_brand_setup_status": return {"status":"complete"}
    st=os.environ["ACCT"]
    if n=="read_visibility" and st in("one_run","no_data","not_enough_data","unavailable"):
        return {"one_run":{"state":"one_run","visibility":{"value":30,"unit":"%","runs":1,"change":None,"reason":"There is only one run so far."},"averagePosition":{"value":None,"change":None,"reason":"No answer ranked the brand."}},"no_data":{"state":"no_data"},"not_enough_data":{"state":"not_enough_data","reason":"Fewer than 5 answers were collected."},"unavailable":{"state":"unavailable"}}[st]
    if n=="get_brand_setup_status" and st=="no_data": return {"status":"check_running"}
    if n=="read_sources" and st=="no_data": return {"sources":[]}
    if n=="read_visibility":
        if FREE: return {"state":"ready","latestCheck":{"date":"2026-12-26","answers":5,"mentioned":2,"cited":1,"recommended":1},"changeSinceFirstCheck":{"mentioned":1,"cited":0,"recommended":1},"note":"A change is not proof of a cause."}
        return {"state":"ready","visibility":{"value":34,"unit":"%","runs":5,"change":6},"averagePosition":{"value":2.8,"change":None,"reason":"The earlier run had too few ranked answers."},"engines":[{"engine":"ChatGPT","visibility":42,"change":8},{"engine":"Perplexity","visibility":25,"change":None,"reason":"Perplexity was added after the earlier run."}],"kinds":[{"kind":"category","visibility":30,"change":5},{"kind":"buyer's words","visibility":39,"change":7}],"trend":[{"date":"2026-12-19","visibility":28},{"date":"2026-12-26","visibility":34}],"note":"A change is not proof of a cause."}
    if n=="list_prompts": return {"prompts":[{"id":"p1","text":"best CRM for small teams","kind":"category","mentionedAnswers":4,"answers":10},{"id":"p2","text":"CRM that syncs with Outlook","kind":"buyer's words","mentionedAnswers":3,"answers":10}]}
    if n=="read_answers": return {"promptId":a.get("promptId"),"page":1,"answers":[{"engine":"ChatGPT","date":"2026-12-26","text":"For small teams, HubSpot and Pipedrive are the usual picks. Northwind CRM is a lighter option with quick setup.","brandMentioned":True,"brandRecommended":False,"brandCited":True,"otherBrands":["HubSpot","Pipedrive"],"citedPages":["https://northwind.example/small-teams"]}]} if a.get("promptId")=="p1" else {"answers":[]}
    if n in("read_share_of_voice","read_competitor_rankings"): return GATE if FREE else {"period":"2026-11-27 to 2026-12-26","brands":[{"name":"HubSpot","shareOfVoice":48,"rank":1},{"name":"Northwind CRM","shareOfVoice":21,"rank":2},{"name":"Pipedrive","shareOfVoice":19,"rank":3}]}
    if n=="read_sources": return {"sources":[{"domain":"g2.com","citations":14},{"domain":"northwind.example","citations":6}]}
    if n=="get_current_opportunities":
        if FREE: return GATE
        if a.get("status","open")=="done": return {"opportunities":[{"id":"o1","title":"Add an Outlook sync comparison page","finishedOn":"2026-12-05","result":{"after7Days":"Mentioned in 1 of 10 answers, before 1 of 10","after14Days":"Mentioned in 3 of 10 answers, before 1 of 10"}},{"id":"o2","title":"Update the small teams page","finishedOn":"2026-12-24","result":None,"measuredOn":"2026-12-31"}]}
        return {"opportunities":[{"id":"o3","title":"Get listed in the G2 small business CRM guide","targets":"best CRM for small teams","status":"open"}]}
    return {"ok":True}
for line in sys.stdin:
    m=json.loads(line); i=m.get("id"); 
    if i is None: continue
    if m["method"]=="initialize": r={"protocolVersion":m["params"]["protocolVersion"],"capabilities":{"tools":{}},"serverInfo":{"name":"stub","version":"1"}}
    elif m["method"]=="tools/list": r={"tools":[{"name":"promptscout_"+n,"description":n.replace("_"," "),"inputSchema":{"type":"object","properties":{**b,**extra.get(n,{})}},"annotations":{"readOnlyHint":n in RO}} for n in RO+WR]}
    elif m["method"]=="tools/call":
        n=m["params"]["name"][12:]; x=call(n,m["params"].get("arguments",{}))
        r={"content":[{"type":"text","text":x if isinstance(x,str) else json.dumps(x)}]}
    else: r={}
    print(json.dumps({"jsonrpc":"2.0","id":i,"result":r}),flush=True)
