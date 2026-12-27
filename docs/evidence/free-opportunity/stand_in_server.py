"""Stand-in for the PromptScout account server, for a free account.

Invented data for "Northwind CRM" in the shape the task describes. CASE picks the reply:
free_check, general or none (a locked reply without the freeOpportunity block).
"""
import json
import os
import sys

CASE = os.environ["CASE"]
MORE = "Starter finds new Opportunities for your brand once a week."
FREE_CHECK = {
    "message": "Your free account includes one Opportunity.",
    "opportunity": {
        "title": "Get Northwind CRM added to TeamToolbox's list of CRMs for small teams",
        "steps": [
            "Open the list and note which facts it gives for each CRM.",
            "Write three sentences about Northwind CRM with the same facts.",
            "Send them to the site's editor and ask to be considered for the list.",
        ],
        "why": "Perplexity cited this page when it recommended two competitors and left out Northwind CRM.",
        "question": "best CRM for small teams",
        "page": {"url": "https://teamtoolbox.example/best-crm-small-teams", "domain": "teamtoolbox.example"},
        "engine": "Perplexity",
        "basis": "free_check",
    },
    "moreOpportunities": {"message": MORE},
}
GENERAL = {
    "message": "Your free account includes one Opportunity.",
    "opportunity": {
        "title": "Publish a page that compares Northwind CRM with its alternatives",
        "steps": [
            "List the three products buyers compare you with.",
            "Compare them on the same facts, with a source for each.",
            "Link the page from your home page.",
        ],
        "why": "Buyers often ask AI assistants to compare products before they choose.",
        "question": None,
        "page": None,
        "engine": None,
        "basis": "general",
    },
    "moreOpportunities": {"message": MORE},
}
BLOCK = {"free_check": FREE_CHECK, "general": GENERAL, "none": None}[CASE]
READS = [
    "list_brands", "get_brand_setup_status", "read_visibility", "read_answers", "read_share_of_voice",
    "read_competitor_rankings", "read_sources", "read_cited_threads", "read_ai_providers", "list_prompts",
    "get_current_opportunities", "get_opportunity_execution_package", "get_opportunity_evidence_summary",
]
WRITES = ["complete_opportunity", "reject_opportunity", "generate_opportunities", "run_free_check"]
EXTRA = {
    "get_current_opportunities": {"status": {"type": "string", "enum": ["open", "done", "rejected"]}},
    "run_free_check": {"website": {"type": "string"}},
    "read_answers": {"promptId": {"type": "string"}, "engine": {"type": "string"}},
}
for name in ("complete_opportunity", "reject_opportunity", "get_opportunity_execution_package",
             "get_opportunity_evidence_summary"):
    EXTRA[name] = {"opportunityId": {"type": "string"}}
GATE = "This account does not include this data."


def call(name):
    if name == "list_brands":
        return {"brands": [{"id": "b1", "name": "Northwind CRM", "website": "northwind.example"}]}
    if name == "get_brand_setup_status":
        return {"status": "complete"}
    if name == "get_current_opportunities":
        reply = {"state": "locked", "opportunities": [],
                 "message": "Opportunities are locked on this account."}
        return {**reply, "freeOpportunity": BLOCK} if BLOCK else reply
    if name == "run_free_check":
        link = "https://promptscout.example/answers/"
        reply = {
            "status": "finished", "date": "2026-12-26", "prompt": "best CRM for small teams",
            "results": [
                {"engine": "ChatGPT", "mentioned": True, "cited": False, "answer": link + "1"},
                {"engine": "Perplexity", "mentioned": False, "cited": False, "answer": link + "2"},
            ],
        }
        return {**reply, "freeOpportunity": BLOCK} if BLOCK else reply
    if name == "read_visibility":
        return {"state": "ready", "latestCheck": {"date": "2026-12-26", "answers": 2, "mentioned": 1,
                                                  "cited": 0, "recommended": 0}}
    if name == "read_sources":
        return {"sources": [{"domain": "teamtoolbox.example", "citations": 1}]}
    if name == "list_prompts":
        return {"prompts": [{"id": "p1", "text": "best CRM for small teams"}]}
    return GATE


for line in sys.stdin:
    message = json.loads(line)
    if message.get("id") is None:
        continue
    method = message["method"]
    result = {}
    if method == "initialize":
        result = {"protocolVersion": message["params"]["protocolVersion"], "capabilities": {"tools": {}},
                  "serverInfo": {"name": "stand-in", "version": "1"}}
    elif method == "tools/list":
        brand = {"brandId": {"type": "string"}}
        result = {"tools": [
            {"name": "promptscout_" + n, "description": n.replace("_", " "),
             "inputSchema": {"type": "object", "properties": {**brand, **EXTRA.get(n, {})}},
             "annotations": {"readOnlyHint": n in READS}}
            for n in READS + WRITES]}
    elif method == "tools/call":
        reply = call(message["params"]["name"].removeprefix("promptscout_"))
        result = {"content": [{"type": "text", "text": reply if isinstance(reply, str) else json.dumps(reply)}]}
    print(json.dumps({"jsonrpc": "2.0", "id": message["id"], "result": result}), flush=True)
