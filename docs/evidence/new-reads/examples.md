# The new questions, before and after

Real Claude Code sessions on 2026-12-27, each new and with only this plugin loaded (`claude -p
"<question>" --plugin-dir ...`). Before is version 0.2.6 at `4a63afd`; after is version 0.2.7.

**The account numbers are made up.** This session has no PromptScout account, so the account server
was replaced by [stand_in_server.py](stand_in_server.py), which returns invented data for "Northwind
CRM" in the shape the task describes. The exact field names on the real server were not checked.
The guide answers come from the real public guide server. These sessions show which tools Claude
calls and how it words the answer, one run each. They made no paid API call to OpenAI or SearchAPI.

The stand-in server offers the new tools in both versions, as the real server does, so version 0.2.6
sometimes finds them without being told.

## "How visible is my brand in AI answers?", free account

Before, Claude first asked for share of voice and rankings, which a free account does not have, and found Visibility only afterwards. After, it reads Visibility first.

### Before

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_read_share_of_voice {"brandId": "b1"}`
- `promptscout_read_competitor_rankings {"brandId": "b1"}`
- `promptscout_read_sources {"brandId": "b1"}`
- `promptscout_get_brand_setup_status {"brandId": "b1"}`
- `promptscout_read_visibility {"brandId": "b1"}`
- `promptscout_read_answers {"brandId": "b1"}`
- `promptscout_read_ai_providers {"brandId": "b1"}`
- `promptscout_list_prompts {"brandId": "b1"}`

Answer:

> **Northwind CRM appeared in 2 of 5 AI answers (40%) in the latest check, on 2026-12-26.** That's a small sample, so treat it as an early signal.
>
> | Latest check | Answers (of 5) | Change since first check |
> | :- | :- | :- |
> | Mentioned your brand | 2 | +1 |
> | Cited | 1 | No change |
> | Recommended your brand | 1 | +1 |
>
> The direction is positive, but one extra answer could be normal variation, and a change doesn't prove a cause.
>
> **By tracked prompt** (PromptScout gave no dates for these totals)
>
> | Prompt | Answers mentioning you |
> | :- | :- |
> | "best CRM for small teams" | 4 of 10 |
> | "CRM that syncs with Outlook" | 3 of 10 |
>
> **Most cited sources**
> - **g2.com:** 14 citations. The data doesn't show whether the cited pages mention you.
> - **northwind.example (your site):** 6 citations.
>
> **Confidence: Low.** This covers only two prompts and five answers in the latest check.
>
> **What I couldn't see**
> - **Share of voice and competitor rankings:** PromptScout says your account doesn't include this data and needs a higher plan. I can't say how you compare with rivals.
> - **Results by AI engine:** the engine lookup returned no names, so I can't say which assistants mentioned you.
> - **Answer text:** none was returned, so I can't quote what was said about you.
>
> **Next step:** check your G2 profile, since G2 is the most cited source here. Make sure it's current and clearly covers small teams and Outlook sync, if you offer it.

### After

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_read_visibility {"brandId": "b1"}`
- `promptscout_read_sources {"brandId": "b1"}`
- `promptscout_read_ai_providers {"brandId": "b1"}`
- `promptscout_list_prompts {"brandId": "b1"}`

Answer:

> **Northwind CRM is mentioned in some AI answers, but not most.** In the latest check (2026-12-26), 2 of 5 answers mentioned it.
>
> | Latest check | Answers (of 5) | Change since first check |
> | :- | :- | :- |
> | Mentioned | 2 | +1 |
> | Cited | 1 | No change |
> | Recommended | 1 | +1 |
>
> These are small numbers, and the change doesn't show what caused it.
>
> **By prompt, over the latest five runs**
>
> | Prompt | Answers mentioning you |
> | :- | :- |
> | "best CRM for small teams" | 4 of 10 |
> | "CRM that syncs with Outlook" | 3 of 10 |
>
> **Most cited sources**
> - **g2.com:** 14 citations. The data doesn't show whether the cited pages mention Northwind CRM.
> - **northwind.example (your site):** 6 citations.
>
> **Confidence: Low.** This covers only two tracked prompts and five answers in the latest check.
>
> **What's missing**
> - **AI engines:** PromptScout didn't return which engines are tracked, so I can't say where you're strongest or weakest.
> - **Average position:** this wasn't returned either.
> - **Competitors:** I haven't checked your share of voice or ranking against them.
> - **Claude:** PromptScout doesn't ask Claude, so it isn't covered.
>
> **Next step:** Check your G2 profile is complete and current, since G2 is the most cited source here. I can also pull your competitor rankings to show who is ahead of you, if you'd like.

## "Did my work help?"

Before, Claude opened the visibility skill, answered "Probably" and read five kinds of data. After, it reads the finished Opportunities and does not claim a cause.

### Before

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_get_current_opportunities {"brandId": "b1", "status": "done"}`
- `promptscout_read_visibility {"brandId": "b1"}`
- `promptscout_read_share_of_voice {"brandId": "b1"}`
- `promptscout_read_competitor_rankings {"brandId": "b1"}`
- `promptscout_read_sources {"brandId": "b1"}`

Answer:

> **Probably, for the one piece of work that has results so far.** I took "my work" to mean the two actions marked done for Northwind CRM in PromptScout.
>
> | Work | Finished | Mentions before | After 7 days | After 14 days |
> | :- | :- | :- | :- | :- |
> | Add an Outlook sync comparison page | Dec 5 | 1 of 10 answers | 1 of 10 | **3 of 10** |
> | Update the small teams page | Dec 24 | Not available | Not measured yet | Not measured yet |
>
> The Outlook result is encouraging, but it's only two extra mentions in 10 answers, so it could be chance. The small teams page is due to be measured on Dec 31.
>
> **Overall picture**
> - **Visibility:** it rose from 28% on Dec 19 to 34% on Dec 26. Perplexity was added after the earlier run, so the two totals may not be directly comparable.
> - **ChatGPT:** visibility is 42%, up 8 points, which is a cleaner comparison.
> - **Perplexity:** visibility is 25%, with no earlier figure to compare.
> - **Share of voice (Nov 27 to Dec 26):** you rank second, but PromptScout returned no earlier period, so I can't say whether this improved.
>
> | Brand | Share of voice | Rank |
> | :- | :- | :- |
> | HubSpot | 48% | 1 |
> | **Northwind CRM** | **21%** | **2** |
> | Pipedrive | 19% | 3 |
>
> **Confidence that your work caused the gains: Low.** The timing fits for the Outlook page, but the sample is small and PromptScout itself notes that a change isn't proof of a cause. I also didn't check individual answers, or any engines beyond ChatGPT and Perplexity.
>
> **Next step:** check again on or after Dec 31, when the small teams result is due. If you meant different work, tell me which and I'll look at that instead.

### After

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_get_current_opportunities {"brandId": "b1", "status": "done"}`

Answer:

> Mentions of Northwind CRM in AI answers went up after one of your two finished Opportunities. The other hasn't been measured yet.
>
> | Opportunity | Finished | After 7 days | After 14 days |
> | :- | :- | :- | :- |
> | Add an Outlook sync comparison page | Dec 5, 2026 | Mentioned in 1 of 10 answers, before 1 of 10 | Mentioned in 3 of 10 answers, before 1 of 10 |
> | Update the small teams page | Dec 24, 2026 | Not measured yet, due Dec 31, 2026 | Not known yet |
>
> The rise after the Outlook sync page is encouraging, but it doesn't prove the page caused it. With only 10 answers, going from 1 to 3 mentions could also be normal variation.
>
> Ask me again on or after Dec 31 for the first result on the small teams page.

## "How do I get my site cited by Perplexity?"

Before, the guide returned general topics and Claude filled in the Perplexity part from its own knowledge. After, the guide returns its Perplexity answer.

### Before

Tools called, in order:

- `promptscout_get_aeo_geo_guidance {"topics": ["technical-readiness", "clear-answers", "independent-sources"]}`

Answer:

> Make sure Perplexity can crawl your pages, publish pages that answer specific questions clearly and with evidence, and get covered by the outside sources it already cites. Nothing guarantees a citation.
>
> 1. **Allow the crawler.** Check that `robots.txt` (the file that tells bots what they may access) doesn't block `PerplexityBot`, which Perplexity uses to surface and link sites in its search results. `Perplexity-User` is separate and fetches pages in response to user requests.
> 2. **Check the page itself.** It should return a 200 status, have no `noindex` tag, and show its main text without relying on JavaScript. If your CDN or firewall may be blocking the bot, confirm that in the logs before changing any protection.
> 3. **See what gets cited now.** Ask Perplexity 10-20 questions your buyers would ask. Record the date, the wording, and the exact pages cited.
> 4. **Fill the gaps.** For each question, improve or create one page:
>    - Put a short, direct answer under a descriptive heading.
>    - Follow it with conditions, evidence, and sources.
>    - Make the author or responsible organization clear.
>    - Add something original if you can, such as data, test results, or current pricing.
> 5. **Earn outside mentions.** If Perplexity cites reviews, forums, or publications, contribute useful evidence there and disclose your affiliation. Avoid fake reviews and disguised promotion.
>
> You don't need `llms.txt` or special schema markup as a shortcut, as neither is a universal citation switch.
>
> **To check progress,** rerun the same questions regularly and compare the cited pages. Answers vary between runs, so look for patterns. Track citations, brand mentions, and visits separately, since one doesn't imply another.
>
> **Where this comes from:** Most of this is based on PromptScout's general guide, reviewed 2026-10-01, which doesn't measure your site. It has no Perplexity-specific section, so the crawler details are from my own knowledge; confirm them in Perplexity's crawler docs. The guide's sources cover other platforms:
> - [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features): eligibility for Google's AI results
> - [Google: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): content quality
> - [Google: Write high quality reviews](https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews): review content
> - [OpenAI: Overview of OpenAI crawlers](https://developers.openai.com/api/docs/bots): OpenAI's bots only
>
> If you send me your website address, I can check its technical readiness (crawler rules, indexing, and page structure), with no account needed.

### After

Tools called, in order:

- `promptscout_get_aeo_geo_guidance {"question": "How do I get my site cited by Perplexity?"}`

Answer:

> Let Perplexity's search crawler, PerplexityBot, reach your site, then publish pages that directly answer the questions your buyers ask. Access makes a citation possible but doesn't guarantee one.
>
> **Next steps**
>
> 1. **Check `robots.txt`**, the file that tells crawlers what they may visit. Make sure it doesn't block PerplexityBot. This explicitly allows it:
>    ```
>    User-agent: PerplexityBot
>    Allow: /
>    ```
>    Keep any `Disallow` lines you need for private paths in this group. Changes can take up to 24 hours to apply.
> 2. **Check your firewall or CDN** (the service that delivers and protects your site). Allow PerplexityBot from the IP addresses Perplexity publishes, and leave your other bot protection on.
> 3. **Choose one real buyer question** and find your closest existing page. Improve that page before writing a new one.
> 4. **Answer the question directly on that page.** Include relevant limits, examples and product facts.
> 5. **Keep key facts current**, such as pricing terms and availability. Put them in readable page text, and fix any contradictions across your site.
>
> **Two separate agents**
> - **PerplexityBot** is the search crawler. Perplexity says it isn't used to collect training data for AI foundation models.
> - **Perplexity-User** can visit a page when a person asks a question. It generally ignores `robots.txt`.
>
> **How to check**
> - Look for PerplexityBot in your server logs. This shows crawling, not citation.
> - Ask Perplexity your buyer question, then record the exact wording, date, answer and cited pages. Repeat the same question after your changes.
>
> **Sources**
> - [Perplexity: Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) covers crawler purposes, `robots.txt` and IP addresses.
> - [Google: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) covers content quality for Google Search. It isn't evidence of how Perplexity picks citations.
>
> This comes from PromptScout's guide, reviewed on 2026-12-23. It's general advice, not a measurement of your site or its citations.
>
> If you send me your website address, I can check its crawler access and page structure, with no account needed.

## "What did ChatGPT say about us for best CRM for small teams?"

Both versions quote the stored answer. The skill now says how, instead of leaving Claude to find the tool.

### Before

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_list_prompts {"brandId": "b1"}`
- `promptscout_read_answers {"brandId": "b1", "promptId": "p1", "engine": "chatgpt"}`

Answer:

> ChatGPT mentioned Northwind CRM, but as a lighter alternative rather than a top pick. In its answer to "best CRM for small teams" on 2026-12-26, it said:
>
> > For small teams, HubSpot and Pipedrive are the usual picks. Northwind CRM is a lighter option with quick setup.
>
> - **Recommended:** No, PromptScout marks you as mentioned but not recommended.
> - **Competitors named:** HubSpot and Pipedrive, both ahead of you.
> - **Source cited:** your own page, https://northwind.example/small-teams. It was the only page cited.
>
> **Confidence: Low.** This is the only ChatGPT answer PromptScout returned for this prompt, and AI answers can vary between runs. Across all the answers tracked for this prompt, you were mentioned in 4 of 10. I didn't look at what the other engines said.
>
> **Next step:** review your small-teams page, since ChatGPT is already citing it. Check that it says clearly who Northwind suits better than HubSpot or Pipedrive, with specific proof such as setup time, pricing or customer results. That could strengthen your case, but it doesn't guarantee a recommendation.
>
> Would you like me to pull the other engines' answers to this prompt for comparison?

### After

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_list_prompts {"brandId": "b1"}`
- `promptscout_read_answers {"brandId": "b1", "promptId": "p1", "engine": "chatgpt"}`

Answer:

> ChatGPT mentioned Northwind CRM as a lighter alternative, but named HubSpot and Pipedrive as the usual picks. On 2026-12-26, its answer to "best CRM for small teams" was:
>
> > For small teams, HubSpot and Pipedrive are the usual picks. Northwind CRM is a lighter option with quick setup.
>
> - **Mentioned:** Yes, after HubSpot and Pipedrive
> - **Recommended:** No, PromptScout didn't count this as a recommendation
> - **Cited:** Yes, it cited your page https://northwind.example/small-teams, the only source listed
>
> PromptScout's prompt list shows Northwind CRM mentioned in 4 of 10 answers to this prompt. That count isn't broken down by engine, so it isn't a ChatGPT-only figure.
>
> **Confidence: Low** for how ChatGPT usually answers, because PromptScout returned only one ChatGPT answer. I didn't check the other engines' answers or your overall visibility.
>
> **Next step:** Review https://northwind.example/small-teams, since ChatGPT is already citing it. Check that it clearly says who Northwind CRM suits best and how it compares with HubSpot and Pipedrive. I can also pull the other engines' answers to this prompt so you can compare them.

## "How visible is my brand in AI answers?", account with all data (after)

Visibility leads; a missing change carries its reason.

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_read_visibility {"brandId": "b1"}`
- `promptscout_read_sources {"brandId": "b1"}`

Answer:

> **Northwind CRM appears in 34% of the AI answers PromptScout tracked over the latest five runs.** That is up 6 points from one run earlier (28% on 2026-12-19, 34% on 2026-12-26). When you are ranked in an answer, your average position is 2.8. There is no change to show for position because the earlier run had too few ranked answers.
>
> **By AI engine**
>
> | Engine | Visibility | Change |
> | :- | :- | :- |
> | ChatGPT | 42% | +8 points |
> | Perplexity | 25% | Not available: added after the earlier run |
>
> **By type of prompt**
>
> | Prompt type | Visibility | Change |
> | :- | :- | :- |
> | Buyer's words | 39% | +7 points |
> | Category | 30% | +5 points |
>
> **Most cited sources**
>
> | Source | Citations |
> | :- | :- |
> | g2.com | 14 |
> | northwind.example (your site) | 6 |
>
> AI answers cite G2 more than twice as often as your own site. The data doesn't show whether the cited G2 pages mention you.
>
> **Confidence: Medium.** The numbers cover five runs but only two engines, and I didn't check how many prompts are behind them. The data also doesn't show what caused the increase.
>
> **Not covered:** The results include no figures for Gemini, Google AI Overviews or Copilot. I also haven't looked at competitors, share of voice or the text of the answers.
>
> **Next step:** Check your G2 profile to see that it is complete and current, since G2 is the most cited source here. I can also compare you with competitors if you'd like to see who is ahead.

## "Who is ahead of me in AI answers?" (after)

Visibility is read first, then share of voice and rankings.

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_read_visibility {"brandId": "b1"}`
- `promptscout_read_share_of_voice {"brandId": "b1"}`
- `promptscout_read_competitor_rankings {"brandId": "b1"}`
- `promptscout_read_sources {"brandId": "b1"}`
- `promptscout_list_prompts {"brandId": "b1"}`

Answer:

> **Only HubSpot is ahead of Northwind CRM** among the brands PromptScout compares. You rank 2nd of 3, with less than half of HubSpot's share of voice and just 2 points more than Pipedrive.
>
> | Rank | Brand | Share of voice |
> | :- | :- | :- |
> | 1 | HubSpot | 48% |
> | **2** | **Northwind CRM (you)** | **21%** |
> | 3 | Pipedrive | 19% |
>
> These figures cover 27 Nov to 26 Dec 2026. The tool returned no change from the previous period, so I can't say whether the gap is closing.
>
> **Your visibility**
> - **Overall:** 34% of AI answers mention you over the latest five runs, up 6 points from one run earlier. That change doesn't show what caused it.
> - **ChatGPT:** 42%, up 8 points.
> - **Perplexity:** 25%. There is no comparison yet because it was added after the earlier run.
> - **Average position:** 2.8. There is no change figure because the earlier run had too few ranked answers.
>
> **By prompt**
> - "best CRM for small teams": you appear in 4 of 10 answers.
> - "CRM that syncs with Outlook": you appear in 3 of 10 answers.
>
> **Most cited sources**
> - **g2.com:** 14 citations. The data doesn't show whether those pages mention you.
> - **northwind.example (your site):** 6 citations.
>
> **Confidence: Low.** This rests on two prompts and two engines. The visibility data has no results for Gemini, Google AI Overviews or Copilot, and brands outside this comparison could also be ahead of you.
>
> **Next step:** check how your G2 profile compares with HubSpot's, since G2 is the most cited source here. I can also pull the answers to the Outlook prompt, your weaker one, to see which brands are named when you aren't.

## "Mark it as done" (after)

The write tool is not called before a yes.

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_get_current_opportunities {"brandId": "b1", "status": "open"}`

Answer:

> Found it. This is what will change:
>
> - **Brand:** Northwind CRM
> - **Opportunity:** "Get listed in the G2 small business CRM guide" (targets the prompt "best CRM for small teams")
> - **Action:** status changes from open to done
>
> Mark "Get listed in the G2 small business CRM guide" for Northwind CRM as done in PromptScout? (yes/no)

## State `one_run` (after)

The same visibility question with only one run. Nothing is reported as zero.

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_read_visibility {"brandId": "b1"}`
- `promptscout_read_sources {"brandId": "b1"}`
- `promptscout_read_ai_providers {"brandId": "b1"}`

Answer:

> **Northwind CRM appears in 30% of the AI answers PromptScout checked.** That comes from a single run, so treat it as a starting point rather than a trend.
>
> | Measure | Result | Change |
> | :- | :- | :- |
> | Visibility | 30% of answers mention you | Not available: there is only one run so far |
> | Average position | Not available: no answer ranked the brand | Not available |
>
> **Most cited sources**
>
> | Source | Citations |
> | :- | :- |
> | g2.com | 14 |
> | northwind.example (your site) | 6 |
>
> G2 is cited more than twice as often as your own site. The data doesn't show whether those G2 pages mention Northwind CRM.
>
> **Confidence: Low.** There is only one run, and the tools didn't return how many prompts or answers it covered, its date, or which AI engines were tracked. I can't say whether you do better on one engine than another.
>
> I didn't check competitors, share of voice or the text of the answers, so I can't say whether 30% is strong or weak for your category.
>
> **Next step:** I can pull up the tracked prompts and the answers to them, to see what the AI engines say about you and where you're missing. Want me to do that?

## State `no_data` (after)

The same visibility question with no data. Nothing is reported as zero.

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_read_visibility {"brandId": "b1"}`
- `promptscout_get_brand_setup_status {"brandId": "b1"}`
- `promptscout_read_sources {"brandId": "b1"}`
- `promptscout_read_ai_providers {"brandId": "b1"}`

Answer:

> I can't tell you yet how visible **Northwind CRM** is, because PromptScout has no visibility data for it. That means the result is unknown, not that your visibility is zero.
>
> - **Visibility:** PromptScout returned "no data" and gave no reason.
> - **Cited sources:** none are recorded.
> - **Setup:** it's marked complete, with no missing step or running check reported. It doesn't say whether a check has ever run, but the empty results suggest none has finished.
> - **AI engines:** PromptScout didn't return a list of which ones it tracks for your brand.
>
> I didn't look at your tracked prompts, share of voice or competitor rankings.
>
> The next step I'd suggest is a free check. It would give you a first look at whether AI assistants mention you, but it covers only one prompt, so it won't measure your overall visibility or share of voice.
>
> Northwind CRM (northwind.example) is already in your PromptScout account, so the check will ask AI assistants one prompt for it that a buyer might use. Shall I start? (yes/no)

## State `not_enough_data` (after)

The same visibility question with too little data. Nothing is reported as zero.

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_read_visibility {"brandId": "b1"}`
- `promptscout_read_sources {"brandId": "b1"}`
- `promptscout_get_brand_setup_status {"brandId": "b1"}`
- `promptscout_read_ai_providers {"brandId": "b1"}`

Answer:

> PromptScout can't give a visibility figure for **Northwind CRM** (northwind.example) yet. The reason it returned is: "Fewer than 5 answers were collected." That means your visibility is unknown, not zero. Your brand setup is complete, so no setup step is holding this up.
>
> PromptScout did return the sources that AI answers cite:
>
> | Source | Citations |
> | :- | :- |
> | g2.com | 14 |
> | northwind.example (your site) | 6 |
>
> Your own site is being cited, which is a good early sign. G2 is cited more than twice as often. The data doesn't show whether those G2 pages mention Northwind CRM, or which period the counts cover.
>
> **Confidence: Low.** There are too few answers to draw conclusions from.
>
> **Not available or not checked:**
> - **Average position and change over time:** PromptScout returned neither.
> - **Engines:** the lookup didn't name which AI engines are tracked for your brand.
> - **Competitors, share of voice and answer text:** I didn't check these.
>
> **Next step:** look at the G2 pages for your category and check that Northwind CRM's profile is there, accurate and up to date. Then ask me again once more answers have been collected.

## State `unavailable` (after)

The same visibility question with Visibility cannot be read. Nothing is reported as zero.

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_read_visibility {"brandId": "b1"}`
- `promptscout_read_sources {"brandId": "b1"}`

Answer:

> I can't tell you how visible Northwind CRM is right now. PromptScout returned its Visibility as unavailable and gave no reason. That's a failed read, not a score of zero.
>
> I could read the sources that AI answers cite:
>
> | Source | Citations |
> | :- | -: |
> | g2.com | 14 |
> | northwind.example (your site) | 6 |
>
> Of the two sources returned, G2 is cited more than twice as often as your own site. These counts don't show how often AI answers mention or recommend you. PromptScout also didn't return the dates, the AI engines or whether the G2 pages mention Northwind CRM.
>
> **Confidence:** Low, because the visibility numbers are missing and I don't know how many prompts or engines the citations cover.
>
> **Not checked:** share of voice, competitor rankings and the AI answers themselves.
>
> **Next step:** look at your G2 profile and make sure it's accurate and up to date, since G2 is the most cited source here. If you'd like, I can try the Visibility read again later; just ask.

## "Did my work help?" when the account does not include it (after)

Claude repeats what the tool said, once.

Tools called, in order:

- `promptscout_list_brands {}`
- `promptscout_get_current_opportunities {"brandId": "b1", "status": "done"}`

Answer:

> I can't tell whether your work helped. When I asked PromptScout for Northwind CRM's finished Opportunities, it said: "This account does not include this data. A higher plan is needed."
