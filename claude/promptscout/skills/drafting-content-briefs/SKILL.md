---
name: drafting-content-briefs
description: Read and create PromptScout content briefs, the outlines for pages or articles that help a brand appear in AI answers. Use when the user asks for a content brief, wants to see existing briefs, or wants to write content that AI assistants will cite. Load it before answering even when the PromptScout server is not connected.
---

# Drafting content briefs

The goal is to help the user get buyers without ads, with a page that answers what buyers ask.

A content brief is an outline PromptScout prepares for a page or article that should help a
brand appear in AI answers. Each one starts from one open Opportunity that needs a page.

This skill reads briefs freely. It changes data in the user's PromptScout account in only one
way, creating a new brief, and that needs the user's explicit confirmation first, as described
under "Write".

## Tools

The tools come from the `promptscout` MCP server bundled with this plugin. In Claude Code their
full names are listed below. In Claude and Cowork the same tools come from the PromptScout
connector, under the short name after `__` (for example `promptscout_list_brands`).

| Step | Full tool name | Changes data |
| :- | :- | :- |
| List brands | `mcp__plugin_promptscout_promptscout__promptscout_list_brands` | No |
| Open Opportunities | `mcp__plugin_promptscout_promptscout__promptscout_get_current_opportunities` | No |
| List briefs | `mcp__plugin_promptscout_promptscout__promptscout_list_content_briefs` | No |
| Read a brief | `mcp__plugin_promptscout_promptscout__promptscout_get_content_brief` | No |
| Create a brief | `mcp__plugin_promptscout_promptscout__promptscout_generate_content_brief` | Yes |

## Not connected

If the tools above are missing or ask for a sign-in, give both of these at once:

- **The way in.** In Claude Code: type /mcp, choose `plugin:promptscout:promptscout` and sign in. In
  Claude: Customize > Plugins > PromptScout > Connectors. A free account is enough and needs no card.
- **Something now, without an account.** Offer the website check and ask for the website. Once the user
  names one, go on with the `checking-website-readiness` skill.

When nobody is there to answer, only say both in the summary.

## Steps

1. **Pick the brand.** Call `mcp__plugin_promptscout_promptscout__promptscout_list_brands`. If
   there are several brands and the user did not name one, ask which one. If there are no brands,
   or the tool says the account has none, offer the free check in one sentence: it adds their
   brand from its website and asks AI assistants one prompt. If the user wants it, follow the `checking-ai-visibility` skill, which
   asks for the website and a clear yes first. If a reply shows a check that is preparing, running or done,
   that skill shows it without asking again.
2. **Look for an existing brief first.** Call
   `mcp__plugin_promptscout_promptscout__promptscout_list_content_briefs` and show the briefs
   with their title, topic or prompt, and date. If one already matches what the user wants, open
   it with `mcp__plugin_promptscout_promptscout__promptscout_get_content_brief` instead of
   creating a new one.
3. **Present a brief** in this order: target prompt or topic, audience, recommended title,
   outline (headings), points to cover, sources AI answers already cite, and
   competitors to beat. Use only what the tool returned; if a section is missing, say so.
4. **Help write the content.** On request, draft the page or article from the brief in the
   conversation. Drafting text here changes nothing in PromptScout.
5. **Pick the Opportunity for a new brief**, when no existing brief fits. Call
   `mcp__plugin_promptscout_promptscout__promptscout_get_current_opportunities`, and again with
   `nextCursor` as `cursor` while there is one. Show the Opportunities that need a page, those whose
   `contentBriefLink.state` is `eligible`, as a numbered list with title and page. Ask which one and end
   your turn, also when there is only one: the choice comes before the yes/no question below. If
   the user named a topic, say which one comes closest. If one is `saved`, open its brief. If none needs a
   page, say so and offer the first open Opportunity with the `acting-on-opportunities` skill. If the
   account does not include Opportunities, say what the tool said, once.
6. **Create the brief** only through the write below.

## Write

### Create a content brief

Tool: `mcp__plugin_promptscout_promptscout__promptscout_generate_content_brief`.

This changes the user's PromptScout account. Follow this rule every time:

- Before the call, show what will be created: the brand and the Opportunity the brief starts from.
- Ask: "Create a content brief for <brand> from '<Opportunity title>' in PromptScout? (yes/no)" and
  end your turn. Call the tool only after the user's next message clearly confirms it, such as
  "yes" or "go ahead". This is the explicit confirmation. Send its `opportunityId`, and no prompt or
  topic.
- A request made before you showed the summary does not count as confirmation, and neither does picking
  an Opportunity. Silence, a question, "maybe" or a change of subject means no: do not call the tool.
- Create one brief per confirmation.
- After the call, open the new brief with
  `mcp__plugin_promptscout_promptscout__promptscout_get_content_brief` and present it as in
  step 3. If creation is still in progress, say so and offer to check again later. If the call
  failed, say so and do not retry without asking again.
