"""Static checks for the PromptScout Codex plugin and its marketplace.

Run from the repository root:  python3 -m unittest discover -s tests -v
Standard library only. tests/schemas holds the two public schemas, unchanged, from
https://agent-plugins.org/schemas/1.0.0/ (read on 2026-12-31).
"""

import json
import re
import sys
import unittest
import xml.etree.ElementTree as ElementTree
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import sync_codex_plugin as sync  # noqa: E402

CLAUDE = ROOT / "claude" / "promptscout"
CODEX = ROOT / "codex" / "promptscout"
SCHEMAS = ROOT / "tests" / "schemas"
MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
NEW_FILES = [
    ROOT / "SECURITY.md", ROOT / "docs" / "listing-codex.md", ROOT / "docs" / "user-flows.md",
    ROOT / "scripts" / "sync_codex_plugin.py", MARKETPLACE,
]
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
SECRET = re.compile(
    r"sk-[A-Za-z0-9_-]{16,}|\bgh[pousr]_[A-Za-z0-9]{20,}|github_pat_|\bAKIA[0-9A-Z]{16}\b|xox[abposr]-"
    r"|eyJ[A-Za-z0-9_-]{10,}\.|PRIVATE KEY-----|(?i:\bbearer\s+[A-Za-z0-9._-]{12,})"
)
# Every host the new files may name. Another one, such as an internal address, fails.
PUBLIC_HOSTS = {
    "www.promptscout.app", "mcp.promptscout.app", "check.promptscout.app", "github.com",
    "agent-plugins.org", "www.w3.org",
}
# Words that only make sense in Claude. "Claude" alone stays: it is also an AI assistant people ask.
CLAUDE_ONLY = re.compile(r"Claude Code|Cowork|ask Claude in|in Claude\b|Claude:|/mcp,|/plugin |/reload|mcp__plugin_")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def codex_files():
    return [p for p in sorted(CODEX.rglob("*")) if p.is_file()]


def schema_errors(value, schema, root, at="$"):
    """The errors of value under the JSON Schema keywords these two schemas use."""
    known = {
        "$schema", "$id", "$defs", "$ref", "title", "description", "type", "const", "enum", "not", "oneOf",
        "pattern", "minLength", "maxLength", "required", "properties", "additionalProperties", "propertyNames", "items",
    }
    if set(schema) - known:
        raise ValueError(f"the test does not know {set(schema) - known}")
    if "$ref" in schema:
        return schema_errors(value, root["$defs"][schema["$ref"].removeprefix("#/$defs/")], root, at)
    kinds = {"object": dict, "array": list, "string": str}
    if "type" in schema and not isinstance(value, kinds[schema["type"]]):
        return [f"{at}: not a {schema['type']}"]
    errors = []
    if "const" in schema and value != schema["const"]:
        errors.append(f"{at}: not {schema['const']}")
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{at}: not one of {schema['enum']}")
    if "not" in schema and not schema_errors(value, schema["not"], root, at):
        errors.append(f"{at}: not allowed")
    if "oneOf" in schema:
        options = [schema_errors(value, option, root, at) for option in schema["oneOf"]]
        if sum(not option for option in options) != 1:
            errors.append(f"{at}: fits {sum(not o for o in options)} of the choices, not 1: {options}")
    if isinstance(value, str):
        if not schema.get("minLength", 0) <= len(value) <= schema.get("maxLength", len(value)):
            errors.append(f"{at}: wrong length")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append(f"{at}: does not match {schema['pattern']}")
    if isinstance(value, list) and "items" in schema:
        for index, item in enumerate(value):
            errors += schema_errors(item, schema["items"], root, f"{at}[{index}]")
    if isinstance(value, dict):
        errors += [f"{at}: no {key}" for key in schema.get("required", []) if key not in value]
        for key, item in value.items():
            if "propertyNames" in schema:
                errors += schema_errors(key, schema["propertyNames"], root, f"{at}.{key}")
            rule = schema.get("properties", {}).get(key, schema.get("additionalProperties", True))
            if rule is False:
                errors.append(f"{at}: unknown {key}")
            elif rule is not True:
                errors += schema_errors(item, rule, root, f"{at}.{key}")
    return errors


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.manifest = load(CODEX / "plugin.json")
        self.interface = self.manifest["extensions"]["com.openai"]["interface"]
        self.claude = load(CLAUDE / ".claude-plugin" / "plugin.json")

    def test_both_files_fit_the_public_schemas(self):
        for name in ("plugin", "mcp"):
            schema = load(SCHEMAS / f"agent-plugins-1.0.0-{name}.schema.json")
            self.assertEqual(schema_errors(load(CODEX / f"{name}.json"), schema, schema), [], name)

    def test_the_schema_check_finds_faults(self):
        schema = load(SCHEMAS / "agent-plugins-1.0.0-plugin.schema.json")
        for change in ({"name": "Prompt Scout"}, {"skills": "./skills/"}, {"keywords": "seo"}, {"$schema": "x"}):
            self.assertTrue(schema_errors({**self.manifest, **change}, schema, schema), change)
        schema = load(SCHEMAS / "agent-plugins-1.0.0-mcp.schema.json")
        for server in ({"type": "http", "url": "https://a"}, {"type": "streamable-http"}):
            mcp = {**load(CODEX / "mcp.json"), "mcpServers": {"a": server}}
            self.assertTrue(schema_errors(mcp, schema, schema), server)

    def test_every_path_exists_inside_the_plugin(self):
        fallback = load(CODEX / ".codex-plugin" / "plugin.json")
        paths = [self.interface["composerIcon"], self.interface["logo"], fallback["skills"], fallback["mcpServers"]]
        for path in paths:
            self.assertTrue(path.startswith("./") and ".." not in path, path)
            self.assertTrue((CODEX / path).exists(), path)
        entry = load(MARKETPLACE)["plugins"][0]
        self.assertEqual(entry["name"], self.manifest["name"])
        self.assertEqual((ROOT / entry["source"]["path"]).resolve(), CODEX)
        self.assertEqual([p for p in CODEX.rglob("*") if p.is_symlink()], [])

    def test_icon_has_an_allowed_size(self):
        # The list: SVG or PNG under 50 KB, 512x512 recommended, no picture inside. OpenAI: square, 48 or more.
        icon = CODEX / self.interface["composerIcon"]
        self.assertEqual(self.interface["logo"], self.interface["composerIcon"])
        self.assertLess(icon.stat().st_size, 50 * 1024)
        svg = ElementTree.parse(icon).getroot()
        self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertEqual((svg.get("width"), svg.get("height")), ("512", "512"))
        self.assertFalse([e.tag for e in svg.iter() if e.tag.endswith(("}image", "}script"))])

    def test_servers_are_those_of_the_claude_plugin(self):
        def addresses(path):
            return {name: server["url"] for name, server in load(path)["mcpServers"].items()}

        self.assertEqual(addresses(CODEX / "mcp.json"), addresses(CLAUDE / ".mcp.json"))
        self.assertEqual(len(addresses(CODEX / "mcp.json")), 2)

    def test_it_says_what_the_claude_plugin_says(self):
        same = ("name", "version", "author", "homepage", "repository", "license", "keywords")
        for field in same:
            self.assertEqual(self.manifest[field], self.claude[field], field)
        self.assertEqual(self.manifest["description"], self.claude["description"].replace("Claude reads", "Codex reads"))
        self.assertEqual(self.interface["displayName"], self.claude["displayName"])
        self.assertEqual(self.interface["supportURL"], self.claude["supportUrl"])
        self.assertEqual(self.interface["privacyPolicyURL"], self.claude["privacyPolicyUrl"])
        self.assertEqual(self.interface["termsOfServiceURL"], self.claude["termsOfServiceUrl"])
        # The other texts are taken from the repository's README.
        readme = " ".join((ROOT / "README.md").read_text(encoding="utf-8").split())
        for sentence in self.interface["longDescription"].split(". "):
            self.assertIn(sentence.rstrip("."), readme)
        for prompt in self.interface["defaultPrompt"]:
            self.assertIn(f'"{prompt}"', readme)


class CopyTests(unittest.TestCase):
    def test_copies_are_current(self):
        for name, text in sync.copies().items():
            path = CODEX / name
            self.assertTrue(path.is_file(), f"{name}: run python3 scripts/sync_codex_plugin.py")
            self.assertEqual(path.read_text(encoding="utf-8"), text, f"{name}: run python3 scripts/sync_codex_plugin.py")

    def test_both_copies_of_the_opportunities_skill_are_equal(self):
        name = "skills/acting-on-opportunities/SKILL.md"
        claude, codex = ((folder / name).read_text(encoding="utf-8") for folder in (CLAUDE, CODEX))
        self.assertEqual(codex.split("\n---\n")[0], claude.split("\n---\n")[0])
        # The rest differs only in tool names and the way to sign in.
        self.assertEqual(codex, sync.codex_text(claude))

    def test_the_plugin_holds_nothing_else(self):
        own = {"plugin.json", "mcp.json", "assets/icon.svg"}
        self.assertEqual({str(p.relative_to(CODEX)) for p in codex_files()}, own | set(sync.copies()))

    def test_every_replacement_is_still_used(self):
        claude = "".join(p.read_text(encoding="utf-8") for p in (CLAUDE / "skills").rglob("*.md"))
        for words, _ in sync.CODEX_WORDS:
            self.assertIn(words, claude)

    def test_no_words_that_are_true_only_in_claude(self):
        for path in codex_files():
            self.assertEqual(CLAUDE_ONLY.findall(path.read_text(encoding="utf-8")), [], path.relative_to(ROOT))


class PublicTextTests(unittest.TestCase):
    def test_no_secret_no_email_no_internal_address(self):
        for path in codex_files() + NEW_FILES:
            text = path.read_text(encoding="utf-8")
            name = path.relative_to(ROOT)
            self.assertIsNone(EMAIL.search(text), name)
            self.assertIsNone(SECRET.search(text), name)
            self.assertLessEqual(set(re.findall(r"https?://([^/\s\"'`)>]+)", text)), PUBLIC_HOSTS, name)

    def test_security_file_names_the_support_page_and_no_time(self):
        text = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
        self.assertIn("https://www.promptscout.app/support", text)
        self.assertIsNone(re.search(r"\b(hours?|days?|weeks?|within)\b", text))

    def test_readme_says_how_to_install_in_codex(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("| [`codex/promptscout`](codex/promptscout) | Codex | Available |", text)
        self.assertIn(
            "codex plugin marketplace add lukasz-starosta/promptscout-plugins\n"
            "codex plugin add promptscout@promptscout\n"
            "codex mcp login promptscout\n",
            text,
        )

    def test_listing_line_has_the_lists_format(self):
        text = (ROOT / "docs" / "listing-codex.md").read_text(encoding="utf-8")
        lines = re.findall(r"(?m)^- \[PromptScout\].*$", text)
        self.assertEqual(len(lines), 1)
        self.assertRegex(
            lines[0], r"^- \[PromptScout\]\(https://github\.com/lukasz-starosta/promptscout-plugins\) - [^.]+\.$"
        )


if __name__ == "__main__":
    unittest.main()
