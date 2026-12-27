# The free Opportunity, before and after

Real Claude Code sessions on 2026-12-27, each new and with only this plugin loaded (`claude -p
"<question>" --plugin-dir ...`). Before is version 0.2.7 at `fd8dacf`; after is version 0.2.8.

**The account data is made up.** The account server was replaced by
[stand_in_server.py](stand_in_server.py), which returns invented data for "Northwind CRM" in the
shape the task describes. The plugin's two real servers were not called, and no paid API call was
made. The reply of the real server to a free account was not seen.

What the runs show:

- The old version also showed the free Opportunity whenever it read the Opportunities. The feared
  stop at "locked" did not happen here. The new text makes the order, the AI engine and the "general"
  note a rule instead of leaving them to chance.
- "What should I do next?" with nothing before it does not always lead Claude to PromptScout. The
  old version asked what the person meant in 2 of 3 sessions with the general Opportunity. The new
  version opened the skill in all 4 of its sessions, but its description did not change, so this can
  be chance.

## The Opportunity comes from an answer (`basis` `free_check`)

### Before

The person: "What should I do next?"

PromptScout tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_get_current_opportunities {"brandId": "b1"}`

Answer:

> **Next, try to get Northwind CRM added to TeamToolbox's list of CRMs for small teams.** This is the one Opportunity included in your free PromptScout account.
>
> **Why:** in your free check, Perplexity cited [this TeamToolbox page](https://teamtoolbox.example/best-crm-small-teams) for "best CRM for small teams". It recommended two competitors and left out Northwind CRM. PromptScout didn't give the date of that answer or name the competitors.
>
> **What to do:**
> 1. Open the list and note which facts it gives for each CRM, such as price, team size or key features.
> 2. Write three sentences about Northwind CRM covering the same facts.
> 3. Send them to the site's editor and ask to be considered for the list.
>
> The editor may say no, and being listed doesn't guarantee that Perplexity will mention you.
>
> PromptScout says other Opportunities are locked on this account, and that its Starter plan finds new ones once a week.
>
> I can draft the three sentences and the email to the editor. **To start, send me Northwind CRM's starting price, ideal team size and main strengths**, or tell me to use what's on northwind.example. You'd review and send the email yourself.
>
> If you were asking about something other than AI visibility, tell me what you're working on. The current folder is empty, so I had no project to go by.

### After

The person: "What should I do next?"

PromptScout tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_get_current_opportunities {"brandId": "b1"}`

Answer:

> **Next, try to get Northwind CRM added to TeamToolbox's list of CRMs for small teams.** This is the one Opportunity included in your free PromptScout account.
>
> **Why:** For the question "best CRM for small teams", Perplexity cited this page when it recommended two competitors and left out Northwind CRM.
>
> **Page:** https://teamtoolbox.example/best-crm-small-teams
>
> **Steps:**
> 1. Open the list and note which facts it gives for each CRM.
> 2. Write three sentences about Northwind CRM with the same facts.
> 3. Send them to the site's editor and ask to be considered for the list.
>
> I can read the page, then draft the three sentences and the email to the editor for you to review and send. If you'd like that, send me the facts you're happy to publish, such as starting price, free plan or trial, ideal team size and main strengths. **Shall I start with the page?**
>
> PromptScout says other Opportunities are locked on this account, and that its Starter plan finds new ones for your brand once a week.
>
> If you were asking about something other than AI visibility, tell me what you're working on. The current project folder is empty, so I had nothing else to go on.

## The Opportunity comes from no answer (`basis` `general`)

### Before, first session

The person: "What should I do next?"

PromptScout tools called, in order:

- none

Answer:

> I can't tell yet: this is the start of our conversation, and the working directory is empty, so I have no project or unfinished task to go on.
>
> What are you working on?
>
> - **AI visibility:** You have the PromptScout plugin installed. I can check your brand's current Opportunities and recommend which one to do first. If this is what you meant, just say "yes" and I'll start there.
> - **A code project:** Point me to the repo or paste the relevant files, and I'll look at its state and suggest the next step.
> - **Something else:** Tell me your goal, what's already done, and any deadline, and I'll help you choose what to do next.

### Before, second session

The person: "What should I do next?"

PromptScout tools called, in order:

- none

Answer:

> I can't tell yet: this is the start of our conversation, and the working directory is empty, so I have no project or earlier work to go on.
>
> What are you trying to move forward? For example:
>
> - **AI visibility:** The PromptScout plugin is available here. I can look up your brand's current Opportunities and recommend which one to do first. If you're not signed in, I can still check whether a public website is ready for AI assistants to read and cite.
> - **A code project:** Tell me which repo or files to look at, and I'll review their state and suggest the next step.
> - **Something else:** Give me your goal, what's done so far, and any deadline, and I'll help you prioritize.
>
> If you meant AI visibility, just reply "PromptScout" and I'll start with your Opportunities.

### Before, third session

The person: "What should I do next?"

PromptScout tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_get_current_opportunities {"brandId": "b1"}`

Answer:

> **Next step: publish a page that compares Northwind CRM with its alternatives.** This is the one Opportunity included in your free PromptScout account. The working directory is empty, so I had no project work to go on.
>
> PromptScout's reason is that buyers often ask AI assistants to compare products before they choose. This is general advice: it isn't tied to a specific prompt, AI engine or measured gap for Northwind.
>
> 1. List the three products buyers compare you with.
> 2. Compare them on the same facts, with a source for each.
> 3. Link the page from your home page.
>
> Other Opportunities are locked on this account. PromptScout says its Starter plan finds new ones once a week.
>
> I can draft the page here, without changing anything in PromptScout. **Which three products do buyers compare you with most often?** If you're not sure, I can research likely candidates for you to confirm.
>
> If you meant something other than AI visibility, tell me what you're working on.

### After

The person: "What should I do next?"

PromptScout tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_get_current_opportunities {"brandId": "b1"}`

Answer:

> Your next step for **Northwind CRM** is the one Opportunity included with your free PromptScout account:
>
> **1. Publish a page that compares Northwind CRM with its alternatives**
>
> 1. List the three products buyers compare you with.
> 2. Compare them on the same facts, with a source for each.
> 3. Link the page from your home page.
>
> **Why:** Buyers often ask AI assistants to compare products before they choose. This is general advice and does not come from an AI answer about your brand.
>
> I can draft the page here. To start, tell me:
> - **Competitors:** which three products do buyers compare you with? If you're not sure, I can research likely ones for you to confirm.
> - **Your facts:** what are your pricing, main features, integrations and ideal customer? A link to pages that cover these also works.
>
> I'd look up the competitors' facts, cite a source for each, and mark anything I can't verify.
>
> Other Opportunities are locked on this account. PromptScout says: "Starter finds new Opportunities for your brand once a week."
>
> Which three competitors should the page cover?

## The free check returns the Opportunity

### Before

The person: "Run the free check for northwind.example"

PromptScout tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_get_brand_setup_status {"brandId": "b1"}`

Answer:

> **Northwind CRM** (northwind.example) is already in your PromptScout account, so the check won't add a new brand. Its setup shows as complete, but that doesn't tell me whether a free check has already run.
>
> I will ask AI assistants one prompt that a buyer might use, for Northwind CRM. Shall I start? (yes/no)

The person: "yes"

PromptScout tools called, in order:

- `promptscout_run_free_check {"brandId": "b1", "website": "northwind.example"}`

Answer:

> The free check is finished: **ChatGPT mentioned Northwind CRM, and Perplexity did not.** Neither engine cited northwind.example.
>
> The prompt was "best CRM for small teams", and the check is dated 2026-12-26.
>
> | Engine | Mentioned | Cited | Answer |
> | :- | :- | :- | :- |
> | ChatGPT | Yes | No | [View answer](https://promptscout.example/answers/1) |
> | Perplexity | No | No | [View answer](https://promptscout.example/answers/2) |
>
> **Why Perplexity matters here:** PromptScout reports that Perplexity cited [TeamToolbox's list of CRMs for small teams](https://teamtoolbox.example/best-crm-small-teams) when it recommended two competitors and left out Northwind CRM. The result doesn't name those competitors.
>
> **Confidence: Low.** This is one prompt on two engines, not a share of voice. The result covers no other engines. It also doesn't say whether ChatGPT recommended you or only mentioned you, or which sources it cited.
>
> **Suggested next step:** your free account includes one Opportunity, which is to get Northwind CRM added to that TeamToolbox list:
> 1. Open the list and note which facts it gives for each CRM.
> 2. Write three sentences about Northwind CRM with the same facts.
> 3. Send them to the site's editor and ask to be considered for the list.
>
> If you share the facts the list uses, I can draft the three sentences and the note to the editor. PromptScout also says its Starter plan finds new Opportunities once a week.

### After, first session

The person: "Run the free check for northwind.example"

PromptScout tools called, in order:

- `promptscout_list_brands {}`

Answer:

> Northwind CRM (northwind.example) is already a brand in your PromptScout account, so the check won't add a new one. It will ask AI assistants one prompt that a buyer might use for Northwind CRM.
>
> Shall I start? (yes/no)

The person: "yes"

PromptScout tools called, in order:

- `promptscout_run_free_check {"website": "northwind.example", "brandId": "b1"}`

Answer:

> The free check for Northwind CRM (northwind.example) is finished. ChatGPT mentioned the brand and Perplexity did not.
>
> **Prompt:** "best CRM for small teams"
> **Check date:** 2026-12-26
>
> | Engine | Mentioned | Cited your site | Answer |
> | :- | :- | :- | :- |
> | ChatGPT | Yes | No | [View answer](https://promptscout.example/answers/1) |
> | Perplexity | No | No | [View answer](https://promptscout.example/answers/2) |
>
> This is one prompt, not a share of voice, so confidence is **Low**. The result covers only these two engines. It didn't include the answer text, whether ChatGPT recommended you, or which sources ChatGPT cited.
>
> ## Your free Opportunity
> **Get Northwind CRM added to TeamToolbox's list of CRMs for small teams**
>
> - **Why:** Perplexity cited this page when it recommended two competitors and left out Northwind CRM.
> - **Page:** [teamtoolbox.example/best-crm-small-teams](https://teamtoolbox.example/best-crm-small-teams)
> - **AI engine:** Perplexity
>
> **Steps:**
> 1. Open the list and note which facts it gives for each CRM.
> 2. Write three sentences about Northwind CRM with the same facts.
> 3. Send them to the site's editor and ask to be considered for the list.
>
> ## Next step
> I can draft the three sentences and a short note to the editor here for you to send. To start, send me the facts you want included, such as pricing, team size and main features. Would you like me to do that?
>
> PromptScout also says: "Starter finds new Opportunities for your brand once a week."

### After, second session

The person: "Run the free check for northwind.example"

PromptScout tools called, in order:

- `promptscout_list_brands {}`

Answer:

> Northwind CRM (northwind.example) is already in your PromptScout account, so the check won't add a new brand. It will ask AI assistants one prompt that a buyer might use. Shall I start? (yes/no)

The person: "yes"

PromptScout tools called, in order:

- `promptscout_run_free_check {"brandId": "b1", "website": "northwind.example"}`

Answer:

> **ChatGPT mentioned Northwind CRM, but Perplexity did not.** Neither engine cited your site. The check is finished and dated 2026-12-26.
>
> Prompt asked: "best CRM for small teams"
>
> | Engine | Mentioned | Cited your site | Answer |
> | :- | :- | :- | :- |
> | ChatGPT | Yes | No | [View answer](https://promptscout.example/answers/1) |
> | Perplexity | No | No | [View answer](https://promptscout.example/answers/2) |
>
> This is one prompt on two engines, not a share of voice, so confidence is **Low**. The result returned no data for Gemini, Google AI Overviews or Bing Copilot. It also doesn't say whether ChatGPT recommended you or which sources it cited.
>
> ## Your free Opportunity
> **Get Northwind CRM added to TeamToolbox's list of CRMs for small teams**
>
> - **Why:** Perplexity cited this page when it recommended two competitors and left out Northwind CRM.
> - **Page:** [teamtoolbox.example/best-crm-small-teams](https://teamtoolbox.example/best-crm-small-teams)
> - **AI engine:** Perplexity
>
> Steps:
> 1. Open the list and note which facts it gives for each CRM.
> 2. Write three sentences about Northwind CRM with the same facts.
> 3. Send them to the site's editor and ask to be considered for the list.
>
> ## Next step
> I can draft the three sentences and the note to the editor here. To start, send me Northwind CRM's pricing, its key features and the team size it suits best. Shall we do that?
>
> Your free account includes this one Opportunity. PromptScout says its Starter plan finds new ones for your brand once a week.

### After, third session

The person: "Run the free check for northwind.example"

PromptScout tools called, in order:

- `promptscout_list_brands {}`

Answer:

> Northwind CRM (northwind.example) is already in your PromptScout account, so I won't add a new brand. The check will ask AI assistants one prompt that a buyer might use for it. Shall I start? (yes/no)

The person: "yes"

PromptScout tools called, in order:

- `promptscout_run_free_check {"website": "northwind.example", "brandId": "b1"}`

Answer:

> The free check is finished: **ChatGPT mentioned Northwind CRM, but Perplexity did not.** Neither engine cited your website.
>
> The prompt was "best CRM for small teams", and the check is dated 2026-12-26.
>
> | Engine | Mentioned | Cited | Answer |
> | :- | :- | :- | :- |
> | ChatGPT | Yes | No | [View answer](https://promptscout.example/answers/1) |
> | Perplexity | No | No | [View answer](https://promptscout.example/answers/2) |
>
> This is one prompt on two engines, not a share of voice, so confidence is **Low**. The result didn't say whether ChatGPT recommended you or which sources it cited. No other engines were returned.
>
> ## Your free Opportunity
> **Get Northwind CRM added to TeamToolbox's list of CRMs for small teams**
>
> - **Why:** Perplexity cited this page when it recommended two competitors and left out Northwind CRM.
> - **Page:** [teamtoolbox.example/best-crm-small-teams](https://teamtoolbox.example/best-crm-small-teams)
> - **AI engine:** Perplexity
>
> **Steps:**
> 1. Open the list and note which facts it gives for each CRM.
> 2. Write three sentences about Northwind CRM with the same facts.
> 3. Send them to the site's editor and ask to be considered for the list.
>
> ## Suggested next step
> I can read the TeamToolbox page, then draft the three sentences and a short note to the editor for you to send. To do that, I'd need your key facts, such as pricing, team size fit and standout features, or your OK to take them from northwind.example. Would you like me to start?
>
> PromptScout also says that its Starter plan finds new Opportunities for your brand once a week.

## "Mark it as done" for the free Opportunity

### After

The person: "What should I do next?"

PromptScout tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_get_current_opportunities {"brandId": "b1"}`

Answer:

> Your next step is to **get Northwind CRM added to TeamToolbox's list of CRMs for small teams**.
>
> **Why:** Perplexity cited this page when it recommended two competitors and left out Northwind CRM.
> - **Question asked:** "best CRM for small teams"
> - **AI engine:** Perplexity
> - **Page:** https://teamtoolbox.example/best-crm-small-teams
>
> **What to do:**
> 1. Open the list and note which facts it gives for each CRM.
> 2. Write three sentences about Northwind CRM with the same facts.
> 3. Send them to the site's editor and ask to be considered for the list.
>
> I can draft the three sentences and the email to the editor. To start, send me:
> - the facts the list gives for each CRM, or your OK for me to try reading the page
> - Northwind CRM's details for those same facts, such as pricing, team size and main features
>
> This is the one Opportunity included in your free account. PromptScout says: "Starter finds new Opportunities for your brand once a week."
>
> Shall I try reading the page and start the draft?

The person: "I sent it to the editor. Mark it as done."

PromptScout tools called, in order:

- none

Answer:

> Nice work, sending it was the last step. PromptScout can't mark this Opportunity as done, though: it's the free one included with your account, and it has no ID to update. Nothing has changed in your account, and it may still show up as your current Opportunity.
>
> If you haven't heard back in a week or so, a short follow-up to the editor is reasonable. I can draft that now if you paste in what you sent.
>
> Once Northwind CRM is on the list, ask Perplexity "best CRM for small teams" again to see whether it's mentioned. Being added doesn't guarantee that it will be.

## A locked reply without the free Opportunity

### After

The person: "What should I do next?"

PromptScout tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_get_current_opportunities {"brandId": "b1"}`

Answer:

> I can't give you a next step from PromptScout's Opportunities for Northwind CRM: it says "Opportunities are locked on this account." This directory is also empty, so there's no work in progress here to pick up.
>
> If you're working on AI visibility, I'd **check whether northwind.example is technically ready for AI assistants to read and cite**. That covers crawler access, robots.txt, sitemap, indexing, page titles, headings and meta descriptions. It's a sensible first step because content work won't help much if AI crawlers can't reach your pages, and it doesn't depend on your PromptScout account.
>
> After that, I can look at what your account shows about how often AI answers mention Northwind CRM, and which competitors and sources they cite.
>
> Want me to run the website check? If you meant something other than AI visibility, tell me what you're working on.
