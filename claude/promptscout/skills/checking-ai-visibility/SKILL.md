---
name: checking-ai-visibility
description: Check how visible a brand is in AI answers with PromptScout. Use for questions like "How visible is my brand in AI answers?", "Did my visibility change?" or "What did ChatGPT say about us?", how often ChatGPT, Gemini, Google AI Overviews, Perplexity or Bing Copilot mention the user's brand, a first free check of a brand, how it compares with competitors, its share of voice, or which sources and threads AI answers cite. Load it before answering even when the PromptScout server is not connected.
---

# Checking AI visibility

The goal is to help the user get buyers without ads. AI answers are one place where buyers look, and
evidence for what to post or change and where.

PromptScout asks ChatGPT, Gemini, Google AI Overviews, Perplexity and Bing Copilot. It does not
ask Claude. An account can track fewer engines, so name only the engines the tools return.

This skill reads data freely. It changes the user's PromptScout account in only one way, the free
check, which adds a brand. That needs the user's explicit confirmation first, as described under
"Write".

## Tools

The tools come from the `promptscout` MCP server bundled with this plugin. In Claude Code their
full names are listed below. In Claude and Cowork the same tools come from the PromptScout
connector, under the short name after `__` (for example `promptscout_list_brands`).

| Step | Full tool name | Changes data |
| :- | :- | :- |
| List brands | `mcp__plugin_promptscout_promptscout__promptscout_list_brands` | No |
| Check setup | `mcp__plugin_promptscout_promptscout__promptscout_get_brand_setup_status` | No |
| Visibility and its change | `mcp__plugin_promptscout_promptscout__promptscout_read_visibility` | No |
| Share of voice | `mcp__plugin_promptscout_promptscout__promptscout_read_share_of_voice` | No |
| Competitor rankings | `mcp__plugin_promptscout_promptscout__promptscout_read_competitor_rankings` | No |
| Cited sources | `mcp__plugin_promptscout_promptscout__promptscout_read_sources` | No |
| Cited threads | `mcp__plugin_promptscout_promptscout__promptscout_read_cited_threads` | No |
| AI engines tracked | `mcp__plugin_promptscout_promptscout__promptscout_read_ai_providers` | No |
| Tracked prompts | `mcp__plugin_promptscout_promptscout__promptscout_list_prompts` | No |
| What the AI engines answered | `mcp__plugin_promptscout_promptscout__promptscout_read_answers` | No |
| Free check | `mcp__plugin_promptscout_promptscout__promptscout_run_free_check` | Yes |

## Not connected

If the tools above are missing or ask for a sign-in, give both of these at once:

- **The way in.** In Claude Code: type /mcp, choose `plugin:promptscout:promptscout` and sign in. In
  Claude: Customize > Plugins > PromptScout > Connectors. A free account is enough and needs no card.
- **Something now, without an account.** Offer the website check and ask for the website. Once the user
  names one, go on with the `checking-website-readiness` skill.

When nobody is there to answer, only say both in the summary.

## Steps

1. **Pick the brand.** Call `mcp__plugin_promptscout_promptscout__promptscout_list_brands`.
   - No brands, but a reply whose `state` shows a check, such as `preparing`, `running` or `ready`: follow
     "Read a check that is already there" below. Do not offer the free check.
   - No brands, or a reply that the account has no brand yet: offer the free check and ask for
     the website, then follow "Run the free check" below. If the user says their brand is already
     in PromptScout, they can sign in again and approve it instead.
   - One brand: use it and name it in your answer.
   - Several brands: list them by name and ask which one to check, unless the user already named
     one.
2. **Check the setup when data looks empty.** If a read below returns no data, call
   `mcp__plugin_promptscout_promptscout__promptscout_get_brand_setup_status`. Never report
   missing data as zero visibility.
   - A check is still running: follow "Read a check that is already there" below on a free account. On
     any other account, say so and offer to look again later.
   - No check has run yet: offer the free check for this brand and follow "Run the free check"
     below, but only on a free account: its setup status says that Opportunities start on Starter. On any
     other account, say that PromptScout checks its prompts on a schedule and offer to look again later.
   - Anything else: tell the user which setup step is missing.
3. **Read Visibility first**, on every account: call
   `mcp__plugin_promptscout_promptscout__promptscout_read_visibility` for that brand. Its `state`
   says what there is to report:
   - `ready`: report the numbers and how they changed.
   - `one_run`: report the numbers, and say there is no earlier run to compare with yet.
   - `no_data`: follow step 2.
   - `not_enough_data`: say there is not enough data yet, and give the reason the tool returned.
   - `unavailable`: say Visibility could not be read now, and offer to try again later.

   Then call `mcp__plugin_promptscout_promptscout__promptscout_read_sources` for the sources AI
   answers cite. If the free check has already finished, show its result too, as described under
   "Read a check that is already there".
4. **Read who is ahead second**, when the user asks who is ahead of them, how they compare or for
   their share of voice:
   - `mcp__plugin_promptscout_promptscout__promptscout_read_share_of_voice`
   - `mcp__plugin_promptscout_promptscout__promptscout_read_competitor_rankings`

   If a tool says the account does not include its data, say what the tool said, once, and answer
   from the reads that do work.
5. **Show what the AI said** when the user asks for it. If that is all they ask, come here straight
   from step 1 and lead with the answer itself:
   - Call `mcp__plugin_promptscout_promptscout__promptscout_list_prompts` and pick the prompt the
     user means. If it is not clear which one, show the prompts and ask.
   - Call `mcp__plugin_promptscout_promptscout__promptscout_read_answers` with that prompt's
     `promptId`, and with `engine` when the user names one. Use `page` for further answers.
   - If no answer comes back, say so. Never write what an engine might have said.
6. **Go deeper only when asked or when it explains a number:**
   `mcp__plugin_promptscout_promptscout__promptscout_read_ai_providers` for which engines are
   tracked, `mcp__plugin_promptscout_promptscout__promptscout_list_prompts` for which prompts
   are tracked, their kind and their results over the latest five runs, and
   `mcp__plugin_promptscout_promptscout__promptscout_read_cited_threads` for the discussion
   threads AI answers cite.

## Write

### Run the free check

Tool: `mcp__plugin_promptscout_promptscout__promptscout_run_free_check`.

This adds the user's brand to their PromptScout account and asks one prompt. Offer it only where step 1
or 2 says so. To start a check, follow this rule every time:

- Ask for the brand's website if the user has not named it. Never guess it.
- Then ask: "I will add <website> as a brand to your PromptScout account and ask AI assistants one
  prompt that a buyer might use. Shall I start? (yes/no)" and end your turn. If the brand is
  already in the account, name it and its website, and say that the check asks one prompt for it
  instead.
- Call the tool only after the user's next message clearly confirms it, such as "yes" or "go
  ahead". This is the explicit confirmation.
- A request made before you asked this does not count as confirmation. Naming the website is not a
  yes. Silence, a question, "maybe" or a change of subject means no: do not call the tool.
- After the call, read the result as described under "Read a check that is already there".
- Show each engine's result as the tool returned it, with the link to the answer. Say that this is
  one prompt, not a share of voice.
- If the result holds `freeOpportunity`, show that Opportunity after the engines' results: its
  title, steps, why, page and AI engine as returned. Leave out what is empty and never guess it. If
  its `basis` is `general`, say that it does not come from an AI answer. Then, as the
  suggested next step, offer to help with the work, such as drafting the content in the
  conversation. After that, say once what the tool said about more Opportunities. It has no ID, so
  never open it, mark it done or dismiss it with the tools.
- If the call failed or the tool refused, say what it said and do not retry without asking again.

### Read a check that is already there

The user may have given the website when they connected. Then a check is on its way, and every tool
answers with it. Reading it starts nothing new, so do not ask for the website or a yes again.

1. Say what runs: one prompt for <website>, and how many answers are in when the reply says so.
2. While it is `preparing` or `running`, wait as long as the reply says, then call the free check tool again
   without a website. Read it at most four times in one turn.
3. When it is done, show the result as described under "Run the free check". If it is still not finished,
   say so, and that asking again shows it.
4. If the reply shows another `state`, say what it says and follow it.

## How to answer

- Lead with Visibility: the share of answers that mention the brand over the latest five runs, its
  average position, and how each changed from one run earlier. When the tool returns counts
  instead, lead with them: how many answers of the latest check mentioned, cited and recommended
  the brand, and the change since the first check. If there is no Visibility to show, lead with the
  free check's result.
- When a number or a change is missing, give the reason the tool returned. Never show it as zero.
- A change is not proof of a cause. Never say what caused it.
- After Visibility, give the brand's share of voice and its rank among competitors when you read
  them, with the period they cover.
- Every claim about what an AI engine said names the **engine**, the **date** of the check, and
  the **source** it cited, exactly as the tool returned them. Quote the answer text when the
  tool returns it, and say whether that answer mentioned, recommended or cited the brand. Never invent or guess an engine, date or source; if the tool did not return one,
  say it is not available.
- When you read the competitors, show them in a short table: brand, share of voice, rank, change since the previous
  period when the tool returns it.
- List the most cited sources as the tool returned them, and say whether each one mentions the user's
  brand when the data shows it.
- Give confidence as High, Medium or Low, based on how many prompts and engines the numbers
  cover, not as a precise percentage.
- Say what was not checked, such as engines or prompts PromptScout does not track for this brand.
- End with one suggested next step that this account can use, such as opening a cited source or,
  when the account includes Opportunities, reviewing them with the `acting-on-opportunities`
  skill.
