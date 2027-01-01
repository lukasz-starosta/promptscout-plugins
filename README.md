# SEO skills for Claude that help your agent get you buyers without ads

PromptScout helps small companies get buyers without paid ads. It finds where your buyers look,
tells you where to post or promote your app and what to write this week, and shows what changed
after. Its evidence is AI answers: it asks ChatGPT, Gemini, Google AI Overviews, Perplexity and
Bing Copilot, and shows how often they mention your brand and which pages they cite for your
competitors.

Ask "Where can I post my app?", "How do I get my first users?" or "Promote my app". A free account
gets one action, Starter new ones every week. Install it in Claude Code 2.1.275 or later:

```text
/plugin install promptscout --marketplace lukasz-starosta/promptscout-plugins
```

The SEO, AEO and GEO skills for Claude say what to post or change, where, and why there. The free
website check needs no account. This repository holds one folder per plugin target:

| Folder | Target | Status |
| :- | :- | :- |
| [`claude/promptscout`](claude/promptscout) | Claude (Claude Code, claude.ai, Cowork) | Available |
| [`codex/promptscout`](codex/promptscout) | Codex | Available |

The repository root is also a Claude plugin marketplace named `promptscout`
([`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json)).

## What to type first

- **With a free account**, no card needed: connect it in [Claude Code](#install-in-claude-code) or
  [Claude](#install-on-claudeai-or-in-the-claude-desktop-app), then type "What should I post this
  week?"
- **Without any account**: type "Is my website ready for AI search?" and give its address.

## The Claude plugin

The `promptscout` plugin adds six workflows (skills) to Claude. Four work with your PromptScout
account:

- **acting-on-opportunities**: reads your Opportunities and does one with you. It writes the post,
  reply, listing or request for you to send, or changes your website's code on a new Git branch for
  you to review. Once the work is live, it records its address. It marks one done or dismisses it
  only after you confirm.
- **reviewing-each-week**: reads what changed and what finished work brought, then names one thing to
  do, where and why. You can schedule it in Claude.
- **checking-ai-visibility**: runs the free check when you have no brand or no result yet, after
  you confirm. With results, it reads your Visibility and how it changed, share of voice,
  competitor rankings, cited sources and what an AI engine answered, with date and source.
- **drafting-content-briefs**: lists and reads your content briefs, and creates a new one from an
  open Opportunity only after you confirm.

Two work without a PromptScout account:

- **checking-website-readiness**: checks up to five public pages of any website you name for
  crawler rules, sitemap, redirects, page titles, headings and meta descriptions. It lists each
  problem with its place, fix and reason.
- **aeo-geo-evidence-guide**: answers questions such as "How can my website appear in ChatGPT
  search?" or "Do I need llms.txt?" from PromptScout's guide, with steps and public sources.

### Without a PromptScout account

The website check and the guide use PromptScout's public website audit server at
`https://check.promptscout.app/mcp`. It needs no account, no sign-in and no payment. The check
covers technical setup only: it does not measure whether AI assistants cite or recommend your
website.

### With a PromptScout account

The account skills connect to PromptScout's hosted MCP server at
`https://mcp.promptscout.app/mcp`, and you sign in to PromptScout the first time Claude uses it.
Any PromptScout account can connect, on any plan. Free has the free check, one Opportunity from
its answers, brands, prompts, AI engines and cited domains. Starter adds share of voice, rankings,
cited threads and new Opportunities once a week. Growth and higher add more Opportunities and
content briefs.

Every account can also read its brand's Visibility and the AI answers to its prompts. On Free,
Visibility is how many answers of the latest check mentioned, cited and recommended your brand.

On a free account you can connect without a brand and ask Claude to run your free check.
PromptScout MCP is in beta; if the sign-in does not work, [contact us](https://www.promptscout.app/contact?utm_source=claude-plugin&utm_medium=github-readme&utm_campaign=claude-plugin).

### Install in Claude Code

Run in Claude Code:

```text
/plugin marketplace add lukasz-starosta/promptscout-plugins
/plugin install promptscout@promptscout
```

On Claude Code 2.1.275 or later, one line does both:

```text
/plugin install promptscout --marketplace lukasz-starosta/promptscout-plugins
```

Then run `/reload-plugins` (or restart Claude Code). The website check works right away:
run `/promptscout:checking-website-readiness example.com`.
To use your PromptScout account, run `/mcp`, select `plugin:promptscout:promptscout` and sign in
to PromptScout in the browser window that opens. Then ask "How visible is my brand in AI answers?"
or, in your website's folder, "Do the first Opportunity".

### Install on claude.ai or in the Claude desktop app

1. Open **Customize > Plugins**.
2. Select **Add > Add marketplace** and enter `lukasz-starosta/promptscout-plugins`.
3. Add the **PromptScout** plugin.
4. To use your PromptScout account, open the plugin's **Connectors** tab, connect PromptScout
   and sign in.

The plugin is then on your account in chat, Cowork and Claude Code.

### Install in Codex

```bash
codex plugin marketplace add lukasz-starosta/promptscout-plugins
codex plugin add promptscout@promptscout
codex mcp login promptscout
```

The last line signs in to PromptScout. The website check works without it: start a new Codex chat and
type `$promptscout:checking-website-readiness example.com`.

## PromptScout's own offer

On a free PromptScout account, some results end with one line from PromptScout about its paid
plan and a discount on the first month. PromptScout writes that line, not Claude.

## Which AI writes what

Opportunities, content briefs and suggested prompts are written by OpenAI models, run by
OpenAI through its API, from PromptScout's aggregated monitoring data. Visibility numbers come
from the answers of the AI assistants PromptScout tracks; PromptScout counts them and does not
rewrite them. The website check and the guide use no AI model.

## What the plugin reads and writes

The plugin stores nothing and brings no program. After your yes, Claude can change your website's
files on a new branch, commit there and run your project's own check. The skills tell it never to
push or publish. When you say that work is live, and after your yes, they send PromptScout its public
address, a one-line note and, for another website, the passage you published there. Apart from the
website or brand name you give for a check and your reason for a dismissal, they tell Claude to send
PromptScout nothing else from your files or the conversation. Claude may open public pages and
forum rules. It reaches PromptScout only through its two MCP servers.

- **Website check, no account**: PromptScout's server reads up to five public pages of the
  website you name, plus its robots.txt and sitemap, and keeps the result for seven days so
  Claude can read it. The guide reads only PromptScout's own guide. The
  plugin tells Claude to send the guide only the name of a topic, or a fixed question with the
  name of an AI assistant or crawler, never your own words. Neither one reads or changes any
  account.
- **Reads**, with the access you grant when you sign in: the brands you granted, their
  setup status, Visibility and how it changed, AI answers to your prompts, share of voice,
  competitor rankings, cited sources and threads, tracked AI engines and prompts, search
  performance, AI traffic to your site, Opportunities with their steps, evidence and results, and content briefs.
- **Writes**, with your PromptScout account. Claude can:
  - **Create** a brand, by running the free check; a prompt; a prompt group; new Opportunities;
    a content brief.
  - **Change** a prompt; the name of a prompt group; which prompts are on; which AI engines are
    asked; the state of an Opportunity (mark it done or dismiss it).
  - **Delete** a prompt; a prompt group.
  - **Send** feedback to PromptScout.

The plugin does not publish anything, pay for anything or change anyone's access.

You approve write permissions when you connect. One covers running the free check, managing
prompts and prompt groups, and changing AI engines. One covers creating Opportunities, marking one
done and dismissing one. One covers creating a content brief. Sending feedback needs no write
permission.

The plugin's skills use only five of these: running the free check, which adds a brand to your
account and asks one prompt, creating Opportunities, marking one done, dismissing one, and
creating a content brief. Each skill tells Claude to ask you first and wait for your yes.
Claude can also use any of these tools without a skill when you ask for it. Then no skill tells
it to ask first. Your own Claude settings decide whether a tool needs your approval before it runs.

PromptScout handles your data under its privacy policy: https://www.promptscout.app/privacy.

## Support

Visit [www.promptscout.app](https://www.promptscout.app/?utm_source=claude-plugin&utm_medium=github-readme&utm_campaign=claude-plugin) or use the [contact form](https://www.promptscout.app/contact?utm_source=claude-plugin&utm_medium=github-readme&utm_campaign=claude-plugin).

## For maintainers

Validate the plugin and the marketplace (needs Claude Code 2.1.281 or later and Python 3):

```bash
./scripts/validate.sh
```

## License

The code and manifests are under the MIT License; see [LICENSE](LICENSE). The PromptScout name
and logo are not licensed.
