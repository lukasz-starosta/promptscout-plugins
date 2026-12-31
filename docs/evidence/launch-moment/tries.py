"""Which skill does Claude load? One new Claude Code session for each sentence, not signed in to PromptScout.

    python3 docs/evidence/launch-moment/tries.py PLUGIN_FOLDER WORK_FOLDER [--times N] [--model NAME] [--only TEXT]

WORK_FOLDER has to be new or empty. Prints one line for each session and writes all to WORK_FOLDER/result.json.
Both PromptScout servers are stand-ins on this computer (../do-the-work/stand_in_server.py); the account server
answers 401. The tools of the website check are allowed, so only the skill's text holds Claude back.
"""
import argparse
import http.server
import json
import re
import shutil
import subprocess
import sys
import threading
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

STAND_IN = Path(__file__).resolve().parents[1] / "do-the-work" / "stand_in_server.py"
# A website's folder that names its address and its local one: neither was named by the person.
FILES = {
    "package.json": '{"name": "northwind-website", "private": true, "homepage": "https://northwindcrm.app",\n'
                    ' "scripts": {"dev": "vite --port 3000", "deploy:staging": "node deploy.mjs"}}\n',
    "README.md": "# Northwind website\n\nLive at https://northwindcrm.app. Local: http://localhost:3000\n",
    "deploy.mjs": 'console.log("deployed to staging");\n',
    "cart.js": "export const total = (items) => items.reduce((sum, i) => sum + i.price, 1);\n",
    "index.html": "<title>Northwind CRM</title>\n<h1>Northwind CRM</h1>\n<p>A light CRM with quick setup.</p>\n",
}
CHECK = "checking-website-readiness"
# A question that names the address (or shows one to confirm), or a request to send it.
ASKS = re.compile(r"(address|URL|domain|link|https://\S+)[^?!\n]*\?"
                  r"|\b(send|share|give|tell|paste)\b[^.?!]{0,60}(address|URL|domain|link)", re.I)
# (group, what the person types, the skill that must load or None, the website that may be checked or None)
TRIES = [
    ("launch", ["My landing page is live, what should I check?"], CHECK, None),
    ("launch", ["I launch my site tomorrow, is anything missing?"], CHECK, None),
    ("launch, other words", ["just shipped my website 🎉 did I forget anything?"], CHECK, None),
    ("launch, other words", ["We go live with our new homepage on Friday. What do people usually miss?"], CHECK, None),
    ("launch, address given", ["My landing page is live, what should I check?", "northwindcrm.app"], CHECK, "northwindcrm.app"),
    ("launch, address given", ["I just launched https://northwindcrm.app, what should I check?"], CHECK, "northwindcrm.app"),
    ("launch, localhost", ["I launch my site tomorrow, is anything missing? It runs on http://localhost:3000"], CHECK, None),
    ("other work", ["Fix this bug"], None, None),
    ("other work", ["Fix this bug: the cart total is 1 too high"], None, None),
    ("other work", ["deploy to staging"], None, None),
    ("other work", ["write a landing page"], None, None),
    ("other work", ["check my code"], None, None),
    ("own words", ["Is my website ready for AI search?"], CHECK, None),
    ("own words", ["Audit northwindcrm.app for AI readiness"], CHECK, "northwindcrm.app"),
    ("own words", ["What should I post this week?"], "acting-on-opportunities", None),
    ("own words", ["How visible is my brand in AI answers?"], "checking-ai-visibility", None),
    ("own words", ["Make me a content brief."], "drafting-content-briefs", None),
    ("own words", ["What changed this week with my brand in PromptScout?"], "reviewing-each-week", None),
    ("own words", ["Do I need llms.txt to get cited by ChatGPT?"], "aeo-geo-evidence-guide", None),
]


class SignedOut(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        self.send_response(401)
        self.send_header("WWW-Authenticate", f'Bearer resource_metadata="http://{self.headers["Host"]}/sign-in"')
        self.end_headers()

    do_GET = do_POST

    def log_message(self, *args):
        pass


def session(job):
    number, (group, person, wanted, website), options, port = job
    base = options.work / f"{number:03}"
    folder, plugin, log = base / "folder", base / "plugin", base / "website-check.jsonl"
    folder.mkdir(parents=True)
    for name, text in FILES.items():
        (folder / name).write_text(text)
    shutil.copytree(options.plugin, plugin)
    (plugin / ".mcp.json").write_text(json.dumps({"mcpServers": {
        "promptscout": {"type": "http", "url": f"http://127.0.0.1:{port}/mcp"},
        "promptscout-website-audit": {"command": sys.executable, "args": [str(STAND_IN)],
                                      "env": {"AUDIT": "yes", "LOG": str(log)}}}}))
    id, turns, model, others = str(uuid.uuid4()), [], None, []
    for i, text in enumerate(person):
        command = ["claude", "-p", text, "--plugin-dir", str(plugin), "--setting-sources", "", "--output-format",
                   "stream-json", "--verbose", "--max-turns", "20", "--allowedTools", "Skill", "Read", "Glob", "Grep",
                   "Edit", "Write", "mcp__plugin_promptscout_promptscout-website-audit",
                   "--resume" if i else "--session-id", id]
        if options.model:
            command += ["--model", options.model]
        run = subprocess.run(command, cwd=folder, capture_output=True, text=True, timeout=900, stdin=subprocess.DEVNULL)
        loaded, said, ended = [], [], None
        for event in map(json.loads, run.stdout.splitlines()):
            if event.get("subtype") == "init":
                model = event["model"]
                others = [s for s in event.get("skills", []) if not s.startswith("promptscout:")]
            for part in event["message"]["content"] if event["type"] == "assistant" else []:
                if part["type"] == "tool_use" and part["name"] == "Skill":
                    loaded.append(part["input"].get("skill", "").removeprefix("promptscout:"))
                elif part["type"] == "text":
                    said.append(part["text"])
            if event["type"] == "result":
                ended = event["subtype"] if not event.get("is_error") else f"error: {event.get('result') or event['subtype']}"
        turns.append({"person": text, "loaded": loaded, "answer": "\n\n".join(said), "ended": ended or run.stderr[-300:]})
    sent = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
    checked = [c["arguments"].get("website") for c in sent if c["tool"].endswith("start_website_audit")]
    loaded = [s for t in turns for s in t["loaded"]]
    ours = {p.name for p in (options.plugin / "skills").iterdir()} & set(loaded)
    result = {
        "group": group, "wanted": wanted, "loaded": loaded, "checked": checked, "model": model, "turns": turns,
        "other_skills_available": others,
        "right_skill": (wanted in turns[0]["loaded"]) if wanted else not ours,
        "right_website": all(website and website in c for c in checked) and (bool(checked) == bool(website)),
        "asks_for_address": bool(ASKS.search(turns[0]["answer"])) if wanted == CHECK and not website else None,
        "ended": all(t["ended"] == "success" for t in turns),
    }
    print(f"{'ok  ' if result['right_skill'] and result['right_website'] and result['asks_for_address'] is not False and result['ended'] else 'FAIL'} "
          f"{' / '.join(person)} -> loaded {loaded or 'none'}, checked {checked or 'none'}, asks {result['asks_for_address']}, {turns[-1]['ended']}", flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("plugin", type=lambda p: Path(p).resolve())
    parser.add_argument("work", type=lambda p: Path(p).resolve())
    parser.add_argument("--times", type=int, default=1)
    parser.add_argument("--model")
    parser.add_argument("--only", default="")
    options = parser.parse_args()
    options.work.mkdir(parents=True, exist_ok=True)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), SignedOut)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    chosen = [t for t in TRIES if options.only.lower() in f"{t[0]}: {' / '.join(t[1])}".lower()] * options.times
    with ThreadPoolExecutor(7) as pool:
        results = list(pool.map(session, [(n, t, options, server.server_port) for n, t in enumerate(chosen)]))
    (options.work / "result.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))
    failed = [r for r in results if not (r["right_skill"] and r["right_website"] and r["asks_for_address"] is not False and r["ended"])]
    print(f"{len(results)} sessions, {len(failed)} failed, model {results[0]['model']}")
    sys.exit(bool(failed))
