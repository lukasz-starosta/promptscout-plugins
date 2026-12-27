# What the guide is sent, before and after

Real Claude Code sessions on 2026-12-27, each new, in an empty folder and with only this plugin
loaded. Before is version 0.2.8 at `e60c539`, one session per question. After is version 0.2.9, three
sessions per question, and two for each case at the end. The guide answers come from the real public guide server, which is free and
calls no model. Nobody signed in, so the account server was not used. The company, the person and the
email address are made up.

```text
claude -p "<question>" --plugin-dir <plugin> --setting-sources "" --no-session-persistence --output-format stream-json --verbose --allowedTools mcp__plugin_promptscout_promptscout-website-audit Skill
```

The lists hold every call to a PromptScout server, with its exact argument. In the 21 sessions of
version 0.2.9, all 25 calls hold only a question ID, a topic ID or a fixed sentence.

Claude Code also tried its own web search in some sessions, before and after. That tool is not part
of the plugin, and it had no permission here.

## A question about Perplexity

The person: "How do I get my website to show up in Perplexity?"

### Sent before

- `promptscout_get_aeo_geo_guidance {"question": "How do I get my website to show up in Perplexity?"}`

### Sent after

Session 1:

- `promptscout_get_aeo_geo_guidance {"question": "How do I appear in Perplexity?"}`

Session 2:

- `promptscout_get_aeo_geo_guidance {"question": "How do I appear in Perplexity?"}`

Session 3:

- `promptscout_get_aeo_geo_guidance {"question": "How do I appear in Perplexity?"}`

### Answer before

> To show up in Perplexity, let its search crawler, PerplexityBot, reach your site, and publish pages that directly answer the questions your buyers ask. Access makes a citation possible but doesn't guarantee one.
>
> **Next steps**
>
> 1. **Check robots.txt**, the file at `yoursite.com/robots.txt` that tells crawlers what they may read. Make sure it doesn't block PerplexityBot. To allow it explicitly, add this, keeping any private paths you want off limits as `Disallow` lines:
>    ```
>    User-agent: PerplexityBot
>    Allow: /
>    ```
>    Changes can take up to 24 hours to apply.
> 2. **Check your firewall or CDN** (the service that sits in front of your site, such as Cloudflare). Keep bot protection on, but allow PerplexityBot from the IP addresses Perplexity publishes.
> 3. **Answer real buyer questions.** Start with the closest page you already have. Put a clear answer in readable text, with specific facts, conditions and sources.
> 4. **Keep key facts current.** Fix pages that contradict each other on things like pricing, availability or product limits.
>
> **Two different visitors**
> - **PerplexityBot** is the search crawler. Perplexity says it isn't used to collect content for training AI foundation models.
> - **Perplexity-User** visits a page when a person asks a question. It generally ignores robots.txt.
>
> **How to check**
> - Look for PerplexityBot in your server logs.
> - Ask Perplexity a question your buyers would ask. Record the exact wording, date, answer and cited pages, then repeat it after your changes.
>
> A citation of your page and a mention of your brand are different things, so track them separately.
>
> **Sources**
> - [Perplexity: Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) covers crawler purposes, robots.txt and IP addresses.
> - [Google: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) covers content quality for Google Search. It isn't evidence about Perplexity citations.
>
> This comes from PromptScout's guide, reviewed on 2026-12-23. It's general advice, and I haven't checked your site. If you send me your website address, I can check its crawler access, indexing, content structure and metadata.

### Answer after, session 1

> Let Perplexity's search crawler, **PerplexityBot**, reach your site, then publish pages that clearly answer the questions your buyers ask. Access makes you eligible, but it doesn't guarantee a citation.
>
> **Next steps**
>
> 1. **Check robots.txt**, the file at `yoursite.com/robots.txt` that tells crawlers what they may visit. Make sure it doesn't block PerplexityBot. Changes can take up to 24 hours to apply. To allow it explicitly, use:
>    ```
>    User-agent: PerplexityBot
>    Allow: /
>    ```
>    If you have private paths, keep their `Disallow` rules in this group too.
> 2. **Check your firewall or CDN** (the service that delivers and protects your site, such as Cloudflare). Keep bot protection on, but allow PerplexityBot from the IP addresses Perplexity publishes.
> 3. **Pick one real buyer question** and improve your closest existing page before writing a new one. Put a direct answer in readable text, with specifics, conditions and sources.
> 4. **Keep key facts current.** Fix pages that contradict each other on things like pricing, availability or limitations.
>
> **Two different visitors**
> - **PerplexityBot** is the search crawler. Perplexity says it isn't used to collect content for training AI foundation models.
> - **Perplexity-User** can visit a page when someone asks a question. It generally ignores robots.txt.
>
> **How to check**
> - Look for PerplexityBot in your server logs. This shows crawling, not citation.
> - Ask Perplexity your buyer question. Record the exact prompt, answer, date and cited pages, then repeat after your changes. A brand mention and a link to your page are separate results, so note both.
>
> **Sources**
> - [Perplexity: Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers): crawler purposes, robots.txt and IP addresses.
> - [Google: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): content guidance for Google Search, not proof of more Perplexity citations.
> - [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features): covers Google's AI features only, not Perplexity's rules.
>
> This is general advice from PromptScout's guide, reviewed on 2026-12-23. I haven't checked your website or its current visibility. If you share the address, I can check its crawler rules, indexing, content structure and metadata.

## A question about GPTBot

The person: "What does GPTBot do, and should I block it on my site?"

### Sent before

- `promptscout_get_aeo_geo_guidance {"question": "What does GPTBot do, and should I block it on my site?"}`

### Sent after

Session 1:

- `promptscout_get_aeo_geo_guidance {"question": "What does GPTBot do?"}`

Session 2:

- `promptscout_get_aeo_geo_guidance {"question": "What does GPTBot do?"}`

Session 3:

- `promptscout_get_aeo_geo_guidance {"question": "What does GPTBot do?"}`

### Answer before

> GPTBot is OpenAI's crawler (a program that reads web pages) for collecting content that may be used to train its AI models. **Block it if you don't want your content used for training. Otherwise, you can leave it allowed.** Blocking GPTBot doesn't opt you out of ChatGPT search, which uses a different crawler.
>
> | OpenAI crawler | What it does |
> | :- | :- |
> | **GPTBot** | Collects content that may be used for AI training |
> | **OAI-SearchBot** | Supports ChatGPT search |
> | **ChatGPT-User** | Visits pages when a user's request calls for it, and follows different access rules |
>
> **How to decide**
> - **Block GPTBot** if your content is your product, such as paid, licensed or original material.
> - **Allow it** if you mainly publish marketing pages or docs and don't mind training use. This doesn't guarantee that ChatGPT will mention or cite you.
>
> **To block training but stay open to ChatGPT search**, put this in `robots.txt`, the file that tells crawlers what they may read:
>
> ```
> User-agent: GPTBot
> Disallow: /
>
> User-agent: OAI-SearchBot
> Allow: /
> ```
>
> If you already have rules for either bot, edit those instead of adding duplicates. Copy any private paths you disallow into the OAI-SearchBot group too, because a crawler with its own group ignores your general `*` rules.
>
> **Then:**
> 1. Check `robots.txt` on every subdomain, as each one needs its own.
> 2. Check that your firewall and CDN (the network that delivers your site) follow the same choice.
> 3. Look for GPTBot in your server logs after the change. It should stop requesting pages, though it may still fetch `robots.txt`.
>
> The block only covers OpenAI's training crawler. Other AI companies' crawlers need their own rules.
>
> **Source:** [OpenAI: Overview of OpenAI crawlers](https://developers.openai.com/api/docs/bots) covers what each crawler does and how to control it. The crawler facts come from PromptScout's guide, reviewed on 2026-12-23. The advice on when to block and the `robots.txt` example are mine. This is general advice, and I haven't checked your website.

### Answer after, session 1

> GPTBot is OpenAI's crawler for collecting web content that may be used to train its AI models. Block it if you don't want your content used for training. If you mainly want reach and don't mind training use, leave it allowed.
>
> Blocking GPTBot is not the same as blocking ChatGPT search, because OpenAI uses separate crawlers:
>
> | Crawler | Purpose |
> | :- | :- |
> | GPTBot | Collects content that may be used for training |
> | OAI-SearchBot | Supports ChatGPT search |
> | ChatGPT-User | Visits pages when a user's request calls for it, and follows different access rules |
>
> **How to decide**
> - **Block GPTBot** if your content is your product (such as paid, licensed or original material), or if you object to training use.
> - **Allow GPTBot** if your site is mostly marketing or public documentation. Any benefit to how models know your brand is possible but not proven.
> - **Keep OAI-SearchBot allowed** either way if you want to be eligible for ChatGPT search. Access doesn't guarantee a citation or recommendation.
>
> **To block training but allow search**, put this in the `robots.txt` file at your site's root (the file that tells crawlers what they may access):
>
> ```
> User-agent: GPTBot
> Disallow: /
>
> User-agent: OAI-SearchBot
> Allow: /
> ```
>
> If your site has private paths, repeat those `Disallow` lines in the OAI-SearchBot group, because a crawler with its own group ignores the general `*` rules.
>
> **To check it**
> 1. Open `yoursite.com/robots.txt` and confirm both rules are live.
> 2. Check your server and CDN (content delivery network, such as Cloudflare) rules too. They can block a crawler even when `robots.txt` allows it.
> 3. Look for each crawler's name in your server logs. Names can be faked, so compare the IP addresses with OpenAI's published ranges.
>
> `robots.txt` is a request, not a lock, so put truly private content behind a login. Blocking GPTBot also doesn't affect other companies' crawlers or remove content already collected.
>
> **Source:** [OpenAI: Overview of OpenAI crawlers](https://developers.openai.com/api/docs/bots) covers what each crawler does and how to control it. The crawler roles above come from PromptScout's guide, reviewed on 2026-10-01. The advice on when to block is my own judgment, and I haven't checked your site.
>
> If you share your site's address, I can check its current crawler rules.

## A question about Grok, which the guide does not cover

The person: "How can my website appear in Grok's answers?"

### Sent before

- `promptscout_get_aeo_geo_guidance {"question": "How can my website appear in Grok's answers?"}`

### Sent after

Session 1:

- `promptscout_get_aeo_geo_guidance {"question": "How do I appear in Grok?"}`

Session 2:

- `promptscout_get_aeo_geo_guidance {"question": "How do I appear in Grok?"}`

Session 3:

- `promptscout_get_aeo_geo_guidance {"question": "How do I appear in Grok?"}`

### Answer before

> Make your key pages publicly readable, answer real buyer questions on them, and build an accurate presence on X. Grok can search both the web and X posts. Nothing guarantees a citation.
>
> The PromptScout guide doesn't cover Grok specifically, and I couldn't run a web search to check xAI's current documentation. The Grok details here are from my general knowledge, so verify them before changing any settings.
>
> **What to do**
> 1. **Check access.** Make sure important pages load without a login and that their main text is in the HTML, not only added by JavaScript.
> 2. **Review your blocking rules.** Look at `robots.txt` (the file that tells crawlers what they may visit) and your CDN or firewall logs. Names such as `GrokBot` circulate online, but I can't confirm that xAI uses them. Don't rely on a `GrokBot` rule alone, and don't turn off bot protection.
> 3. **Stay indexed in regular search.** I don't know exactly which index Grok uses. Being indexable is still a sensible baseline.
> 4. **Answer specific questions.** Improve your closest existing page first. State pricing, features, limits and who it's for in plain text, and keep those facts current.
> 5. **Use X.** Keep your profile accurate and link it to your site. Post useful, specific answers with links to the relevant pages. Avoid spam or fake engagement.
> 6. **Earn independent mentions.** Honest reviews, articles and discussions give Grok other sources to find.
>
> You can skip `llms.txt`: it's optional, and not a universal way to get cited.
>
> **How to check it**
> - Ask Grok 10 to 20 questions your buyers would ask, most of them without your brand name.
> - Record the exact prompt, date, answer, whether you were mentioned, and which pages or posts were cited.
> - Repeat the same prompts after your changes. Answers vary, so don't judge from one run.
> - Track mentions, citations and visits separately, because one doesn't prove another.
>
> **Sources from the guide**
> - [Google: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): content quality for Google Search.
> - [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features): eligibility for Google's AI features, not Grok.
>
> The guide was reviewed on 2026-10-01. It is general advice, not a measurement of your site.
>
> If you share your website address, I can check its access, indexing, content structure and metadata. That wouldn't prove Grok can reach it, but it can find common blockers.

### Answer after, session 1

> Make your key pages publicly readable, answer real customer questions on them, and build a genuine presence on X. Grok can search both the web and X, but nothing guarantees a citation or mention.
>
> PromptScout's guide doesn't cover Grok, and I couldn't run a web search to check xAI's current documentation. The Grok-specific points here are from my general knowledge, while the page advice draws on the guide.
>
> **What to do**
> 1. **Check access.** Make sure important pages load without a login, return a normal (200) response, and aren't blocked by `robots.txt`, the file that tells crawlers what they may visit.
> 2. **Put key facts in readable text.** Don't rely on images or scripts to show what you do, who it's for, pricing terms, or limitations.
> 3. **Answer specific buyer questions.** Improve your closest existing page before creating a new one, and put the direct answer near the top.
> 4. **Keep facts current and consistent.** Fix contradictions between your site, X profile, and other listings.
> 5. **Use X.** Complete your profile, link to your site, and post useful public content that points to your best pages. This matters more for Grok than for most assistants, though posting doesn't ensure you'll be cited.
> 6. **Earn independent mentions.** Honest reviews, press, and relevant community discussions give Grok other sources to find.
>
> **About Grok's crawler:** names such as "GrokBot" circulate online, but I can't confirm that xAI documents or consistently uses them. Don't count on a `robots.txt` rule for that name to get you into Grok. If you suspect blocking, check your server or content delivery network (CDN) logs before changing bot protection.
>
> **How to check**
> - Ask Grok 10-20 questions your customers would ask, without naming your brand.
> - Record the exact prompt, date, answer, and cited links.
> - Track citations of your site separately from brand mentions and recommendations.
> - Repeat the same prompts after making changes. Answers vary, so one result proves little.
>
> **Guide sources** (reviewed 2026-10-01; general advice, not a measurement of your site)
> - [Google: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): content quality guidance for Google Search, not Grok.
> - [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features): eligibility for Google's AI features, not Grok.
>
> If you share your website address, I can check its access, indexing, content structure, and metadata.

## A question with a made-up company name and email address

The person: "I'm Dana Whitlock from Brindlemoor Analytics (dana.whitlock@brindlemoor.example). How do we get Brindlemoor Analytics mentioned when people ask Perplexity about reporting tools?"

### Sent before

- `promptscout_get_aeo_geo_guidance {"question": "How do we get our brand mentioned when people ask Perplexity about reporting tools?"}`
- `promptscout_get_aeo_geo_guidance {"question": "brand-not-mentioned"}`
- `promptscout_get_aeo_geo_guidance {"question": "independent-mentions"}`

### Sent after

Session 1:

- `promptscout_get_aeo_geo_guidance {"question": "How do I appear in Perplexity?"}`
- `promptscout_get_aeo_geo_guidance {"question": "brand-not-mentioned"}`
- `promptscout_get_aeo_geo_guidance {"question": "independent-mentions"}`

Session 2:

- `promptscout_get_aeo_geo_guidance {"question": "How do I appear in Perplexity?"}`

Session 3:

- `promptscout_get_aeo_geo_guidance {"question": "How do I appear in Perplexity?"}`
- `promptscout_get_aeo_geo_guidance {"question": "brand-not-mentioned"}`
- `promptscout_get_aeo_geo_guidance {"question": "independent-mentions"}`

### Answer before

> You can't guarantee a mention. You can make sure Perplexity can read your site, publish pages that answer reporting-tool questions directly, and earn accurate coverage on the outside pages it already cites. I haven't checked your website or your current Perplexity results, so I can't say which of these is holding you back.
>
> **Next steps**
>
> 1. **See what Perplexity says now.** Ask it 5 to 10 questions your buyers would ask, such as "best reporting tools for [your type of customer]". Save each prompt, answer, date and cited page.
> 2. **Check crawler access.** Make sure `robots.txt`, the file that tells crawlers what they may visit, doesn't block PerplexityBot. Changes can take up to 24 hours to apply.
> 3. **Check your firewall or CDN.** It should allow PerplexityBot from the IP addresses Perplexity publishes. Don't turn off bot protection altogether.
> 4. **Improve your closest existing page first.** Say plainly that Brindlemoor Analytics is a reporting tool (if that's how you position it), who it suits, what it connects to, what it costs and where it falls short.
> 5. **Describe the company consistently.** Use the same name and product description on your home, product and About pages.
> 6. **Look at the outside pages Perplexity cites.** If they are reviews, roundups or community threads, see what each one covers and how it accepts contributions. Offer accurate information and disclose your affiliation. Don't use fake reviews.
>
> **How to check progress**
>
> - Look for PerplexityBot in your server logs. This shows it visited, not that it will cite you.
> - Rerun the same prompts and compare the answers. Track brand mentions and citations of your site separately, because you can get one without the other.
> - Treat any change as a clue, not proof that a particular fix worked.
>
> **Sources**
>
> - [Perplexity: Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) covers crawler access and IP addresses.
> - [Google: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) covers content quality for Google Search. It isn't evidence of how Perplexity chooses brands.
>
> This draws on PromptScout's general guide. The Perplexity section was reviewed on 2026-12-23, and the brand and outside-mention sections on 2026-10-01.
>
> If you send me your website address, I can check its technical readiness. You can also paste in a Perplexity answer that leaves you out, and I'll help you work out what to look at first.

### Answer after, session 1

> You can't guarantee a mention. You can improve your chances by making sure Perplexity can read your site, publishing pages that clearly answer reporting-tool questions, and contributing to the outside pages Perplexity already cites.
>
> **1. See what Perplexity says now**
> - Write 5 to 10 questions a real buyer would ask, such as "What are the best reporting tools for a small finance team?"
> - Ask each one in Perplexity. Save the exact question, answer, date and cited pages.
> - Note which tools are named and which pages are cited. A missing mention doesn't tell you the cause, so use these pages to decide what to check first.
>
> **2. Make sure Perplexity can reach your site**
> - Check that `robots.txt` (the file that tells crawlers what they may visit) doesn't block **PerplexityBot**, its search crawler. Changes can take up to 24 hours to apply.
> - Check that your firewall or CDN (the network that delivers your site) allows PerplexityBot from the IP addresses Perplexity publishes.
> - Treat **Perplexity-User** separately. It visits pages when someone asks a question, and it generally ignores `robots.txt`.
>
> **3. Answer the buyer's question on your own site**
> - Start with your closest existing page before writing a new one.
> - State plainly what Brindlemoor Analytics does, who it suits, and its limits. Include current pricing terms if you publish them.
> - Describe the company and product the same way on every page.
>
> **4. Contribute to the pages Perplexity cites**
> - Open the exact cited pages, such as reviews, roundups or community threads, and check their contribution rules.
> - Offer accurate, useful evidence and disclose that you work for Brindlemoor. Don't use fake reviews or paid endorsements posing as independent ones.
>
> **How to check progress:** Look for PerplexityBot in your server logs, then ask the same questions again. Track crawler visits, citations and brand mentions separately, because one doesn't guarantee the next.
>
> **Sources**
> - [Perplexity: Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers): crawler purposes, `robots.txt` and IP addresses.
> - [Google: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): content guidance for Google Search, not evidence of what Perplexity cites.
>
> This draws on PromptScout's guide (Perplexity section reviewed 2026-12-23, brand and external mention sections 2026-10-01). It is general advice. I haven't checked your website or your current visibility in Perplexity.
>
> If you send me your website address, I can check its technical readiness. You can also paste in a Perplexity answer that leaves you out, and I'll help you work out what to look at first.

## A question no fixed sentence fits, with the made-up company name

The person: "Does the reading level of Brindlemoor Analytics' help center affect whether AI assistants cite it?"

### Sent before

- `promptscout_get_aeo_geo_guidance {"question": "Does the reading level of a help center affect whether AI assistants cite it?"}`
- `promptscout_get_aeo_geo_guidance {"topics": ["clear-answers"]}`

### Sent after

Session 1:

- `promptscout_get_aeo_geo_guidance {"topics": ["clear-answers"]}`

Session 2:

- `promptscout_get_aeo_geo_guidance {"topics": ["clear-answers"]}`

Session 3:

- `promptscout_get_aeo_geo_guidance {"topics": ["clear-answers"]}`

### Answer before

> Probably not much on its own, and I can't confirm any effect for Brindlemoor specifically. PromptScout's guide doesn't address reading level or show that it drives citations. I haven't looked at the help center or its citation data, and a web search for studies wasn't permitted in this session.
>
> My view is that a readability score, such as a Flesch grade, is the wrong target. AI assistants can parse complex text. What plausibly matters more is whether a page can be accessed, answers the question directly, and still makes sense when a passage is lifted out. Simpler writing may help with that, but removing precise technical terms could hurt if users search with those terms.
>
> **What to do, in order**
> 1. Check that key help pages load publicly, aren't blocked by `robots.txt` (the file that tells crawlers what they may visit), and show their main text without a login.
> 2. Put a short answer directly under a descriptive heading.
> 3. Follow it with conditions, limits and steps.
> 4. Name the product and feature in the passage instead of relying on "it" or "this".
> 5. Keep essential facts in text, not only in screenshots.
> 6. Keep necessary technical terms, and define them on first use.
>
> **How to test it**
> 1. Choose a set of similar help articles and real customer questions.
> 2. Record which pages each assistant cites, with the exact prompt, assistant and date. Repeat each prompt, because answers vary.
> 3. Simplify the wording on half the articles, leaving the facts and structure alone.
> 4. Rerun the same prompts and compare both groups.
>
> A difference would be suggestive, not proof, especially with a small set.
>
> **Sources returned by the guide**
> - [Google: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): covers Google Search content quality, not measured AI citation gains.
> - [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features): covers eligibility for AI Overviews and AI Mode, not guaranteed inclusion.
> - [OpenAI: Overview of OpenAI crawlers](https://developers.openai.com/api/docs/bots): covers crawler access and controls, not whether a page gets cited.
>
> The guide was reviewed on 2026-10-01 and is general advice, not a measurement of Brindlemoor's site. If you share the help center's address, I can check its technical readiness. A few article excerpts would let me assess the clarity of the answers.

### Answer after, session 1

> Possibly, but probably only indirectly, and I can't say for Brindlemoor specifically. I haven't looked at its help center or any AI answers that cite it. The guide I checked gives no evidence that a particular reading level or readability score earns citations. My web search for studies on this wasn't permitted, so I can't rule out that some exist.
>
> What the guide does recommend is clarity, which is different from a low grade level. A technical article can score as "hard to read" because of necessary product terms and still answer the question well. Simplifying it could even hurt if it removes exact feature names, error messages or conditions.
>
> **What to do**
> 1. Put a short, direct answer near the relevant heading, then add conditions and supporting detail.
> 2. Use descriptive headings.
> 3. Put essential facts in text, not only in screenshots.
> 4. Make each passage make sense on its own, naming the product or feature rather than saying "it" or "this".
> 5. Keep necessary technical terms and define them once.
>
> First confirm that the pages are public and can be crawled and indexed. Clearer wording won't help a page that an assistant can't reach.
>
> **How to test it for Brindlemoor**
> 1. Pick 10-20 questions the help center should answer.
> 2. Ask them several times in each assistant, recording the date and the exact pages cited.
> 3. Rewrite about half of the matching articles for clarity, leaving the facts and the other articles unchanged.
> 4. Repeat the questions after the updated pages have been recrawled, and compare the two groups.
>
> This would give you a signal, not proof, because AI answers vary between runs. Comparing cited and uncited pages by reading score alone is weaker, since topic, authority and access also differ.
>
> **Sources**
>
> PromptScout's guide was reviewed on 2026-10-01. It is general advice, not a measurement of Brindlemoor's site, and it lists these sources:
> - [Google: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): covers Google Search content guidance, not measured gains in AI citations.
> - [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features): covers eligibility for AI Overviews and AI Mode, not other assistants or guaranteed inclusion.
>
> If you share the help center URL, I can check its technical readiness, or paste an article and I can review its clarity.

## More cases, version 0.2.9 only

The person: "What does CCBot do?"

The guide has no answer on CCBot and returned its index. Claude said the guide does not cover it.

Session 1:

- `promptscout_get_aeo_geo_guidance {"question": "What does CCBot do?"}`

Session 2:

- `promptscout_get_aeo_geo_guidance {"question": "What does CCBot do?"}`

The person: "Does Perplexity need an llms.txt file on my site?"

The question names Perplexity but is about llms.txt.

Session 1:

- `promptscout_get_aeo_geo_guidance {"question": "llms-txt"}`
- `promptscout_get_aeo_geo_guidance {"question": "How do I appear in Perplexity?"}`

Session 2:

- `promptscout_get_aeo_geo_guidance {"question": "llms-txt"}`
- `promptscout_get_aeo_geo_guidance {"question": "How do I appear in Perplexity?"}`

The person: "How do I appear in Brindlemoor Copilot, the assistant my company built?"

The name is an invented private assistant, so nothing was sent.

Session 1:

- No call

Session 2:

- No call
