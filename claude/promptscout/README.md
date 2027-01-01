# PromptScout for Claude

PromptScout helps small companies get buyers without paid ads. It finds where your buyers look,
tells you where to post or promote your app and what to write this week, and shows what changed
after. Its evidence is AI answers: it asks ChatGPT, Gemini, Google AI Overviews, Perplexity and
Bing Copilot, and shows how often they mention your brand and which pages they cite for your
competitors.

## What to type first

- **With a free account**, no card needed: connect it as shown under [Setup](#setup), then type "What
  should I post this week?"
- **Without any account**: type "Is my website ready for AI search?" and give its address.

## The skills

The skills say what to post or change, where, and why there. This plugin adds six workflows to
Claude. Four work with your PromptScout account:

- **acting-on-opportunities**: reads your Opportunities and does one with you. It writes the post,
  reply, listing or request for you to send, or changes your website's code on a new Git branch for
  you to review. Once the work is live, it records its address. It marks one done or dismisses it
  only after you confirm.
- **reviewing-each-week**: reads what changed and what finished work brought, then names one thing to
  do, where and why. You can schedule it in Claude.
- **checking-ai-visibility**: runs the free check when you have no brand or no result yet, after
  you confirm. With results, it reads your Visibility and how it changed, then share of voice,
  competitor rankings and cited sources. It can also show what an AI engine answered to one of
  your prompts. Answers name the AI engine, the date and the source.
- **drafting-content-briefs**: lists and reads your content briefs, and creates a new one from an
  open Opportunity only after you confirm.

Two need no PromptScout account:

- **checking-website-readiness**: checks up to five public pages of any website for crawler
  rules, sitemap, redirects, page titles, headings and meta descriptions, and lists each fix.
  Just launched, or about to? Ask what to check or what is missing.
- **aeo-geo-evidence-guide**: answers questions about appearing in AI answers, such as llms.txt
  or schema markup, from PromptScout's guide with public sources.

## Setup

The website check and the guide use PromptScout's public website audit server: no account, no
sign-in. They check technical setup only and do not measure whether AI assistants cite your
website.

The account skills connect to PromptScout's hosted MCP server. Sign in to PromptScout the first
time Claude uses it: in Claude, connect it on the plugin's **Connectors** tab under
**Customize > Plugins**; in Claude Code, type /mcp and choose `plugin:promptscout:promptscout`.

Any PromptScout account can connect, on any plan. Free has the free check, one Opportunity from
its answers, brands, prompts, AI engines and cited domains. Starter adds share of voice, rankings,
cited threads and new Opportunities once a week. Growth and higher add more Opportunities and
content briefs.

Every account can also read its brand's Visibility and the AI answers to its prompts. On Free,
Visibility is how many answers of the latest check mentioned, cited and recommended your brand.

On a free account you can connect without a brand and ask Claude to run your free check.
PromptScout MCP is in beta; if the sign-in does not work, contact PromptScout support from its
website.

## PromptScout's own offer

On a free PromptScout account, some results end with one line from PromptScout about its paid
plan and a discount on the first month. PromptScout writes that line, not Claude.

## Which AI writes what

Opportunities, content briefs and suggested prompts are written by OpenAI models, run by
OpenAI through its API, from PromptScout's aggregated monitoring data. Visibility numbers come
from the answers of the AI assistants PromptScout tracks; PromptScout counts them and does not
rewrite them. The website check and the guide use no AI model.

## What it reads and writes

The plugin stores nothing and brings no program. After your yes, Claude can change your website's
files on a new branch, commit there and run your project's own check. The skills tell it never to
push or publish. When you say that work is live, and after your yes, they send PromptScout its public
address, a one-line note and, for another website, the passage you published there. Apart from the
website or brand name you give for a check and your reason for a dismissal, they tell Claude to send
PromptScout nothing else from your files or the conversation. Claude may open public pages and
forum rules. The website check reads up to five public pages of the website you name, plus its
robots.txt and sitemap, and changes nothing.
The plugin tells Claude to send the guide only the name of a topic, or a fixed question with the
name of an AI assistant or crawler, never your own words.
With your account, the plugin reads your brands, visibility data, AI answers to your prompts,
Opportunities with their results and content briefs through PromptScout's account
server. Through the same server, Claude can:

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

PromptScout's privacy policy is linked from its website.

## Support

Use the contact form on PromptScout's website.

## License

MIT for the code and manifests; see [LICENSE](LICENSE). The PromptScout name and logo are not
licensed.
