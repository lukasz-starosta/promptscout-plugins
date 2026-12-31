# The Codex plugin: what was run

Run on 2026-12-31 in the cloud session, from the pushed branch, with Codex 0.180.0 and no sign-in to Codex or
PromptScout. `scanner.txt` holds the output of the list's scanner.

## Install from the branch

```text
$ codex --version
codex-cli 0.180.0
$ codex plugin marketplace add lukasz-starosta/promptscout-plugins --ref feat/SL-2935-Ql3pDkx7rR
Added marketplace `promptscout` from https://github.com/lukasz-starosta/promptscout-plugins.git#feat/SL-2935-Ql3pDkx7rR.
Installed marketplace root: ~/.codex/.tmp/marketplaces/promptscout
$ codex plugin add promptscout@promptscout
Added plugin `promptscout` from marketplace `promptscout`.
Installed plugin root: ~/.codex/plugins/cache/promptscout/promptscout/0.2.13
$ codex plugin list
Marketplace `promptscout`
~/.codex/.tmp/marketplaces/promptscout/.agents/plugins/marketplace.json

PLUGIN                   STATUS              VERSION  SOURCE
promptscout@promptscout  installed, enabled  0.2.13   ~/.codex/.tmp/marketplaces/promptscout/codex/promptscout
$ codex mcp list
Name                       Url                                Bearer Token Env Var  Status   Auth         
promptscout                https://mcp.promptscout.app/mcp    -                     enabled  Not logged in
promptscout-website-audit  https://check.promptscout.app/mcp  -                     enabled  Unsupported  
```

"Not logged in" is the PromptScout account server before `codex mcp login promptscout`. "Unsupported" is the
website check server: it has no sign-in.

## What Codex gives the model

The model was replaced by a local stand-in that saves Codex's request and answers with a fixed text, so no
paid call was made.

- The skill list names all six: `promptscout:acting-on-opportunities`, `promptscout:aeo-geo-evidence-guide`,
  `promptscout:checking-ai-visibility`, `promptscout:checking-website-readiness`,
  `promptscout:drafting-content-briefs` and `promptscout:reviewing-each-week`.
- `$promptscout:checking-website-readiness example.com` put that skill's text in the request.
- The website check server's tools are in the group `mcp__promptscout_website_audit`:
  `promptscout_get_aeo_geo_guidance`, `promptscout_get_website_audit` and `promptscout_start_website_audit`.
- The stand-in asked for `promptscout_get_aeo_geo_guidance`. Codex called the public server and got the guide.
- The account server's group is `mcp__promptscout`. This was read with a local server in its place.
- `codex mcp login promptscout` finds the plugin's server; another name gives "No MCP server named". This was
  also tried with the local server.

## Sign-in from Codex

`codex mcp login promptscout`, the last line of the README's install part, was run against the live site. A small
script stood in for the desktop's browser command and kept the address that Codex opened. Chromium then opened
that address:

```text
$ codex mcp login promptscout
Authorize `promptscout` by opening this URL in your browser: (one-time address on PromptScout's sign-in service)

302  PromptScout's sign-in service
307  https://www.promptscout.app/oauth/mcp/consent
200  https://www.promptscout.app/auth/login     "Log in to your account"
```

- Codex registered itself with the sign-in service and waited for the answer until it was stopped.
- **Sign up** on that page leads to `/auth/sign-up` with the approval screen as the next page.
- Pictures: `after-codex-sign-in-1440.png` and `after-codex-sign-in-390.png`.
- It stops there. This session has no local copy or preview of the PromptScout app, so no account was made.

## Icon

`after-plugin-icon-1440.png` shows `codex/promptscout/assets/icon.svg` at 32 and 512 pixels on white and on
`#212121`; `after-plugin-icon-390.png` is the same for a narrow screen.

The pictures are in the commit that `pages.json` names as `images_commit`.

## Before this change

The repository could already be added in Codex, which reads the Claude marketplace when there is no Codex one.
The skills then told people to type `/mcp` and choose `plugin:promptscout:promptscout`, which is Claude Code's
way to sign in, and named tools that Codex does not have.

## Not tried

- The steps after the log-in page (account, **Allow**, return to Codex), and an answer from a real model.
- The ChatGPT desktop app and its scheduled tasks. Those lines follow OpenAI's page
  https://learn.chatgpt.com/docs/automations.
