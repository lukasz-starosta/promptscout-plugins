# PromptScout for Claude

PromptScout shows how often AI assistants such as ChatGPT, Perplexity, Gemini and Claude mention
your brand, which sources they cite, and what you can do to appear more often. This plugin adds
five workflows to Claude. Two need no PromptScout account:

- **checking-website-readiness**: checks up to five public pages of any website for crawler
  rules, sitemap, redirects, page titles, headings and meta descriptions, and lists each fix.
- **aeo-geo-evidence-guide**: answers questions about appearing in AI answers, such as llms.txt
  or schema markup, from PromptScout's guide with public sources.

Three work with your PromptScout account:

- **checking-ai-visibility**: lists the brands you granted, then reads share of voice, competitor
  rankings and cited sources. Answers name the AI engine, the date and the source.
- **acting-on-opportunities**: reads your current Opportunities and the steps for one, then marks
  it done or dismisses it only after you confirm.
- **drafting-content-briefs**: lists and reads your content briefs, and creates a new one only
  after you confirm.

## Setup

The website check and the guide use PromptScout's public website audit server: no account, no
sign-in. They check technical setup only and do not measure whether AI assistants cite your
website.

The account skills connect to PromptScout's hosted MCP server. Sign in to PromptScout the first
time Claude uses it: in Claude, connect it on the plugin's **Connectors** tab under
**Customize > Plugins**; in Claude Code, connect the plugin's `promptscout` server from the MCP
server list.
Any PromptScout account with a brand can connect, on any plan. Free gets part of the visibility
data, Starter gets all of it, and Growth and higher also get Opportunities and content briefs.
PromptScout MCP is in beta; if your sign-in shows no brand to approve, contact PromptScout
support from its website.

## Which AI writes what

Opportunities, content briefs and suggested questions are written by OpenAI models, run by
OpenAI through its API, from PromptScout's aggregated monitoring data. Visibility numbers come
from the answers of the AI assistants PromptScout tracks; PromptScout counts them and does not
rewrite them. The website check and the guide use no AI model.

## What it reads and writes

The plugin stores nothing and runs nothing on your computer. The website check reads up to five
public pages of the website you name, plus its robots.txt and sitemap, and changes nothing. With
your account, it reads your brands, visibility data, Opportunities and content briefs through
PromptScout's account server. It writes only after you confirm in the conversation: marking an
Opportunity done, dismissing one, asking PromptScout to create new Opportunities, and creating a
content brief. PromptScout's privacy policy is linked from its website.

## Support

Use the contact form on PromptScout's website.

## License

MIT for the code and manifests; see [LICENSE](LICENSE). The PromptScout name and logo are not
licensed.
