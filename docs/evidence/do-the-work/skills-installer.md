# Does `npx skills add` work with this repository?

Checked on 2026-12-27 with the package `skills` 1.12.2 from npm. Nothing was installed from this
repository's public address: the tool ran on a local copy, without a network connection.

## It finds the skills: yes

The code reads `.claude-plugin/marketplace.json`, takes each plugin's `source` and looks in its
`skills` folder (`getPluginSkillPaths` in `dist/_chunks/discovery.mjs`). On the local copy,
`skills add <folder> --list` printed "Found 6 skills" and named all six.

## They work without the plugin's servers: no

`skills add <folder> -a claude-code -s '*' -y --copy` copied six `SKILL.md` files and nothing else.
`.mcp.json`, which names PromptScout's two servers, was not copied. Claude Code then ran in that folder
with no server connected:

- "Is example.com ready for AI search?": "I couldn't check example.com [...] PromptScout's website
  check isn't connected in this session, because its tools aren't available to me."
- "Do the first Opportunity.": "I haven't started the first Opportunity yet, because PromptScout
  isn't connected, so I can't read your list."

Only one of the two is proven, so the README does not name this way of installing.
