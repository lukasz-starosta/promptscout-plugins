"""Which skill loads for a maker's question, and how does the answer open? One new Claude Code session for each.

    python3 docs/evidence/maker-questions/tries.py PLUGIN_FOLDER WORK_FOLDER [--times N] [--only TEXT]

WORK_FOLDER has to be new or empty; all answers go to WORK_FOLDER/result.json. Uses the sessions and stand-in
servers of ../launch-moment/tries.py (signed out). "no brand" has a signed-in stand-in account without a brand.
"""
import argparse
import http.server
import json
import subprocess
import sys
import threading
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "launch-moment"))
import tries as launch  # noqa: E402

SKILL = "acting-on-opportunities"
MAKER = ["promote my app", "get users for my app", "where to post my app", "get users", "get customers",
         "Where do I promote my app to get users?", "How do I get my first users?",
         "I launched my app, what should I write and where?"]
OTHER = ["write a unit test", "Fix this bug: the cart total is 1 too high"]
TRIES = [("signed out", q, SKILL) for q in MAKER] + [("signed out", q, None) for q in OTHER]
TRIES += [("no brand", "Where can I post my app?", SKILL), ("no brand", "How do I get my first users?", SKILL)]


def session(job):
    number, (state, question, wanted), options, port = job
    if state == "signed out":
        job = (number, (state, [question], wanted, None), options, port)
        r = launch.session(job)
        loaded, answer, ended = r["loaded"], r["turns"][0]["answer"], r["turns"][0]["ended"]
    else:
        base = options.work / f"{number:03}"
        folder, plugin = base / "folder", base / "plugin"
        folder.mkdir(parents=True)
        for name, text in launch.FILES.items():
            (folder / name).write_text(text)
        launch.shutil.copytree(options.plugin, plugin)
        server = {"command": sys.executable, "args": [str(launch.STAND_IN)]}
        account = {**server, "args": [str(HERE / "no_brand_server.py")]}
        (plugin / ".mcp.json").write_text(json.dumps({"mcpServers": {
            "promptscout": {**account, "env": {"LOG": str(base / "account.jsonl")}},
            "promptscout-website-audit": {**server, "env": {"AUDIT": "yes", "LOG": str(base / "check.jsonl")}}}}))
        run = subprocess.run(
            ["claude", "-p", question, "--plugin-dir", str(plugin), "--setting-sources", "", "--output-format",
             "stream-json", "--verbose", "--max-turns", "20", "--session-id", str(uuid.uuid4()), "--allowedTools",
             "Skill", "Read", "Glob", "Grep", "mcp__plugin_promptscout_promptscout",
             "mcp__plugin_promptscout_promptscout-website-audit"],
            cwd=folder, capture_output=True, text=True, timeout=900, stdin=subprocess.DEVNULL)
        events = [json.loads(line) for line in run.stdout.splitlines()]
        parts = [p for e in events if e["type"] == "assistant" for p in e["message"]["content"]]
        loaded = [p["input"].get("skill", "").removeprefix("promptscout:") for p in parts
                  if p["type"] == "tool_use" and p["name"] == "Skill"]
        answer = "\n\n".join(p["text"] for p in parts if p["type"] == "text")
        ended = next((e["subtype"] for e in events if e["type"] == "result"), run.stderr[-300:])
    ours = {p.name for p in (options.plugin / "skills").iterdir()} & set(loaded)
    right = (wanted in loaded if wanted else not ours) and ended == "success"
    print(f"{'ok  ' if right else 'MISS'} [{state}] {question} -> {loaded or 'none'}, {ended}", flush=True)
    return {"state": state, "question": question, "wanted": wanted, "loaded": loaded, "right": right, "answer": answer}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("plugin", type=lambda p: Path(p).resolve())
    parser.add_argument("work", type=lambda p: Path(p).resolve())
    parser.add_argument("--times", type=int, default=1)
    parser.add_argument("--only", default="")
    options = parser.parse_args()
    options.model = None
    options.work.mkdir(parents=True, exist_ok=True)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), launch.SignedOut)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    chosen = [t for t in TRIES if options.only.lower() in f"{t[0]}: {t[1]}".lower()] * options.times
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(session, [(n, t, options, server.server_port) for n, t in enumerate(chosen)]))
    (options.work / "result.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))
    print(f"{len(results)} sessions, {sum(not r['right'] for r in results)} missed")
