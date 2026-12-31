#!/usr/bin/env python3
"""Write the copied files of the Codex plugin. Run it after a change in either plugin:

    python3 scripts/sync_codex_plugin.py

Two formats fix where these files are, so they cannot live in one place:
- Agent Plugins 1.0.0 reads skills only from skills/ inside the plugin, and refuses a link that
  leads out of it. The skills are the Claude ones, with CODEX_WORDS in place of Claude's own words.
- The check of the public Codex list asks for .codex-plugin/plugin.json too. It is made from plugin.json.
tests/test_codex_plugin.py fails when a copy differs. Standard library only.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAUDE = ROOT / "claude" / "promptscout"
CODEX = ROOT / "codex" / "promptscout"

# (words in the Claude skill, words in the Codex skill), used in this order.
CODEX_WORDS = [
    (
        "In Claude Code their\n"
        "full names are listed below. In Claude and Cowork the same tools come from the PromptScout\n"
        "connector, under the short name after `__` (for example `promptscout_list_brands`).",
        "Their full\nnames in Codex are listed below.",
    ),
    (
        "In\n"
        "Claude Code their full names are listed below. In Claude and Cowork the same tools appear\n"
        "under the short name after `__` (for example `promptscout_start_website_audit`).",
        "Their\nfull names in Codex are listed below.",
    ),
    (
        "In\n"
        "Claude Code its full name is listed below. In Claude and Cowork the same tool appears under\n"
        "the short name after `__` (`promptscout_get_aeo_geo_guidance`).",
        "Its\nfull name in Codex is listed below.",
    ),
    (
        "In Claude Code: type /mcp, choose `plugin:promptscout:promptscout` and sign in. In\n"
        "  Claude: Customize > Plugins > PromptScout > Connectors. A free account is enough and needs no card.",
        "In a terminal, run `codex mcp login promptscout`, then log in and press Allow in\n"
        "  the browser. Start a new Codex chat after that. A free account is enough and needs no card.",
    ),
    ("put this look on a schedule in Claude,", "put this look on a schedule,"),
    (
        "- **In Claude or Cowork:** ask Claude in a conversation to run this every week on a day and time,\n"
        "  check what it proposes and confirm. The PromptScout plugin has to be added and connected there. It\n"
        "  also runs while the computer is off.\n"
        "- **In Claude Code:** in the Claude desktop app, open the Code tab, then Scheduled, then New task.\n"
        '  Under Advanced settings, turn on "Only on this computer" and pick the website\'s folder. It runs only\n'
        "  while the app is open and the computer is awake. Run it once by hand and allow the tools listed\n"
        "  above, or a later run can stop and wait for that permission.\n",
        "- **In the ChatGPT desktop app:** ask in a Codex chat to run this every week on a day and time, check\n"
        "  what it proposes and confirm. The PromptScout plugin has to be installed and signed in there. Keep\n"
        "  the app open and the computer on. Codex CLI has no schedule of its own.\n",
    ),
    ("mcp__plugin_promptscout_promptscout-website-audit__", "mcp__promptscout_website_audit__"),
    ("mcp__plugin_promptscout_promptscout__", "mcp__promptscout__"),
]


def codex_text(claude_text):
    for claude, codex in CODEX_WORDS:
        claude_text = claude_text.replace(claude, codex)
    return claude_text


def compatibility_manifest():
    data = json.loads((CODEX / "plugin.json").read_text(encoding="utf-8"))
    del data["$schema"]
    interface = data.pop("extensions")["com.openai"]["interface"]
    data.update(skills="./skills/", mcpServers="./mcp.json", interface=interface)
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def copies():
    """Each copied file, as its path in the Codex plugin and its text."""
    files = {
        str(path.relative_to(CLAUDE)): codex_text(path.read_text(encoding="utf-8"))
        for path in sorted((CLAUDE / "skills").rglob("*"))
        if path.is_file()
    }
    files["LICENSE"] = (CLAUDE / "LICENSE").read_text(encoding="utf-8")
    files[".codex-plugin/plugin.json"] = compatibility_manifest()
    return files


if __name__ == "__main__":
    for name, text in copies().items():
        path = CODEX / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print(path.relative_to(ROOT))
