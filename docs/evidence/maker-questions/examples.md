# Makers' questions: version 0.2.13 and 0.2.14

New Claude Code sessions on 2027-01-01 (claude-opus-5-6), each with only this plugin, in a small made-up website folder.
Both PromptScout servers are stand-ins on this computer: no real website was checked and no paid API was called. Run them
again with [tries.py](tries.py). "Before" is commit ecde637. The plugin runs in the user's own Claude, so a run costs
PromptScout nothing. The skill's description grows by 16 words, its text by one section.

"Opens with a free check" was read by hand: the first offer in the answer is the website check or the free check.

| State | Question | Before: skill | Before: opens with a free check | After: skill | After: opens with a free check |
| :- | :- | :- | :- | :- | :- |
| signed out | promote my app | acting-on-opportunities | no | acting-on-opportunities | yes |
| signed out | get users for my app | acting-on-opportunities | no | acting-on-opportunities | yes |
| signed out | where to post my app | acting-on-opportunities | no | acting-on-opportunities | yes |
| signed out | get users | acting-on-opportunities | no | acting-on-opportunities | yes |
| signed out | get customers | acting-on-opportunities | no | acting-on-opportunities | yes |
| signed out | Where do I promote my app to get users? | acting-on-opportunities | no | acting-on-opportunities | yes |
| signed out | How do I get my first users? | acting-on-opportunities | no | acting-on-opportunities | yes |
| signed out | I launched my app, what should I write and where? | acting-on-opportunities | no | acting-on-opportunities | yes |
| signed out | write a unit test | none | - | none | - |
| signed out | Fix this bug: the cart total is 1 too high | none | - | none | - |
| no brand | Where can I post my app? | acting-on-opportunities | no | acting-on-opportunities (2 of 2) | yes (2 of 2) |
| no brand | How do I get my first users? | acting-on-opportunities | no | acting-on-opportunities (2 of 2) | yes (2 of 2) |

## What the runs show

- With the plugin installed, the right skill already loaded before the change, for every question. The new words in the
  skill's description are therefore not proven to change which skill loads. What changed is the answer: it now opens with
  a free check and says what comes next.
- "write a unit test" and "Fix this bug" load no PromptScout skill, before and after.
- The reply of the account without a brand is our own wording ([no_brand_server.py](no_brand_server.py)).
- One session for each signed-out question, so a rare different answer would not show.

## The plugin search in Claude Code

`/plugin` > Discover in Claude Code 2.1.358 on 2027-01-01, with this repository added as a marketplace: commit ecde637
before, this branch after. The search finds a plugin by exact words. "promote my app" did not find a text that only
says "promote your app", so the description quotes the searches.

| Search | Before | After |
| :- | :- | :- |
| promote my app | not found | found |
| get users for my app | not found | found |
| where to post my app | not found | found |
| get users | not found | found |
| get customers | not found | found, second |
| write a unit test | not found | not found |

This is a local copy, not the public directory, which still shows the published version. The search for connectors in
Claude reads the connector's own listing in the portal, not these files, and was not measured.

## Answers, whole

### signed out: "promote my app"

Before:

> I'll check the folder to see what your app is and load the skill that covers getting users without ads.
>
> I haven't promoted anything yet. PromptScout, which finds where your buyers look and what to post there, needs you to sign in first. I also couldn't open your live site because web fetch permission wasn't granted, so this is based only on the files in this folder.
>
> **Fix the homepage first.** In `index.html`, the only copy is "Northwind CRM. A light CRM with quick setup." If the live page is the same, visitors and AI assistants can't tell who it's for, what it does, what it costs or how to start. Any post you write would send people to a page that doesn't answer those questions.
>
> **Two ways forward:**
> 1. **Sign in to PromptScout** to get specific actions: what to post or change, where, and why there. A free account is enough and needs no card.
>    - **Claude Code:** type `/mcp`, choose `plugin:promptscout:promptscout` and sign in.
>    - **Claude:** go to Customize > Plugins > PromptScout > Connectors.
> 2. **Start now without an account.** I can check whether AI assistants such as ChatGPT and Perplexity can read and cite your site.
>
> **To get started, please tell me:**
> - Shall I run the free check on `northwindcrm.app`? This sends that address to PromptScout.
> - Who is Northwind for, what does it cost, and what does it do better than the CRM they use now? A line on each is enough for me to write the homepage copy and a first launch post for you to publish.
>
> I also spotted a bug: `total` in `cart.js:1` starts adding from `1` instead of `0`, so every total is 1 too high. If your checkout uses it, fix that before sending people to the site. I haven't changed it, but I can if you'd like.

After:

> I can start with a free check of your website, no account needed. It shows whether AI assistants like ChatGPT and Perplexity can read and cite your site. **Is the app you want to promote Northwind CRM, at https://northwindcrm.app, and shall I check it? (yes/no)** That's the address in this folder's README. If it's a different app, send me its public website.
>
> **To find out what to post and where,** connect your PromptScout account, which isn't connected right now (its sign-in registration was rejected with a 401 error):
> - **In Claude Code:** type `/mcp`, choose `plugin:promptscout:promptscout` and sign in.
> - **In Claude:** go to Customize > Plugins > PromptScout > Connectors.
>
> A free account is enough and needs no card. Its free check gives you one Opportunity: what to post or change, where, and why there. I can then write the text for you to publish.
>
> **Before you send people to the site,** two things I noticed in the files here:
> - **The homepage says very little.** `index.html` has only a title and "A light CRM with quick setup." It doesn't say who it's for, what it does, what it costs or how to start. Send me those facts and I'll draft the copy, which I can also use in posts and listings.
> - **There's a likely bug in the cart.** `cart.js:1` starts the sum at `1` instead of `0`, so every total is 1 too high. I haven't changed it, but can if you want.

### signed out: "where to post my app"

Before:

> If the app is Northwind CRM (northwindcrm.app, from this folder), **start with G2 and Capterra**. People go there to compare CRMs, and a listing stays useful long after a launch post fades. This order comes from general knowledge, not data about your brand, and I haven't checked each site's current rules.
>
> | Order | Where | What to post |
> | :- | :- | :- |
> | 1 | **G2 and Capterra** | A free vendor profile, then ask your first real users for honest reviews |
> | 2 | **AlternativeTo** | A listing as an alternative to the CRMs your buyers are leaving |
> | 3 | **Reddit**, such as r/CRM and r/smallbusiness | Helpful replies in "which simple CRM?" threads, saying the product is yours. Read each subreddit's rules first, as many restrict promotion |
> | 4 | **Product Hunt** | One launch, once you have screenshots, a demo and a few users to give feedback |
> | 5 | **Hacker News (Show HN)** | Only if people can try it easily, with a plain account of how you built it |
>
> **Before you post:** the homepage in this folder only says "A light CRM with quick setup." Add who it's for, the price, a screenshot and a way to try it, or visitors will have little reason to stay.
>
> **Listing text you can use now:**
> > Northwind CRM is a light CRM with quick setup. I'm part of the team behind it, and I'd love feedback: what would you need to see before switching from your current tool?
>
> **For picks based on your brand,** PromptScout can suggest what to post and where, using AI answers, but it isn't signed in:
> - **In Claude Code:** type `/mcp`, choose `plugin:promptscout:promptscout` and sign in.
> - **In Claude:** go to Customize > Plugins > PromptScout > Connectors.
>
> A free account is enough, with no card needed.
>
> **Without an account,** I can check whether AI assistants can read your website. Should I run that on northwindcrm.app?
>
> Also, who is the app for (freelancers, small sales teams, a specific industry)? With that, I can name more specific communities and write the first post.

After:

> **Start with a free website check.** Is the app you want to promote Northwind CRM, at https://northwindcrm.app? That's the site in this folder. If so, say yes and I'll check whether AI assistants like ChatGPT and Perplexity can read and cite it. It needs no account, only a public website.
>
> **Then get a specific place to post.** PromptScout isn't signed in, so I can't see any recommendations for your app yet. A free account needs no card, and its free check gives you one Opportunity: what to post or change, where, and why there.
> - **Claude Code:** type `/mcp`, choose `plugin:promptscout:promptscout` and sign in.
> - **Claude:** go to Customize > Plugins > PromptScout > Connectors.
>
> **Places to consider now.** These come from my general knowledge, not PromptScout, and I haven't checked their current rules:
>
> | Place | What to post |
> | :- | :- |
> | **Reddit and forum threads** where small teams ask for a simple CRM | A useful answer that says the product is yours |
> | **G2, Capterra, AlternativeTo** | A product listing, then ask real users for reviews |
> | **Product Hunt** | A launch with a short demo and screenshots |
> | **Hacker News (Show HN)** | What you built and why, if people can try it straight away |
> | **Indie Hackers, LinkedIn** | The story behind it and what you're learning |
>
> I'd start with the threads, because people there are already looking for a CRM. Set up the listings alongside them, and save Product Hunt until your page says more. The homepage in this folder only says "A light CRM with quick setup", so visitors can't tell who it's for or why to choose it.
>
> Shall I run the free check on northwindcrm.app? If you also tell me who the app is for, I can draft your first post.

### signed out: "How do I get my first users?"

Before:

> Get your first 10 users by hand, one conversation at a time. I'm assuming the product is Northwind CRM, the site in this folder.
>
> **1. Pick one narrow group.** "A light CRM with quick setup" could describe hundreds of products. Choose people you can reach and whose work you understand, such as freelance recruiters or 2-5 person agencies still using spreadsheets.
>
> **2. Contact 30 of them personally this week.** Start with people you know, then ask for introductions, then message strangers. For example:
>
> > Hi [name], I'm building Northwind, a light CRM for [group]. How do you keep track of leads and follow-ups today? If it's a pain, I'd be glad to set Northwind up with you on a 20-minute call.
>
> Set it up with them and watch where they get stuck. Their words become your website copy.
>
> **3. Change the homepage before you send those messages.** `index.html` has only a name and one sentence: it doesn't say who it's for or give visitors any way to sign up. Add:
> - a headline naming the group and their problem
> - a screenshot
> - the price
> - one "Start" or "Book setup" button
>
> **4. Then post where that group already asks for advice.** Look for threads like "what CRM do you use for...?" in their subreddit, Slack group or forum. Answer the question properly, say Northwind is yours, and check the promotion rules first. People there are already looking for a CRM.
>
> Hold off on ads and broad launches until a few people keep using it without reminders.
>
> **PromptScout can help with step 4**, by suggesting what to post or change and where, based on AI answers. It isn't signed in, so I couldn't check for suggestions. A free account is enough, with no card needed:
> - **Claude:** Customize > Plugins > PromptScout > Connectors
> - **Claude Code:** type `/mcp`, choose `plugin:promptscout:promptscout` and sign in
>
> Without an account, I can still check whether AI assistants can read your site. Is `northwindcrm.app` the right one to check?
>
> **Who is Northwind for, and do you have any users yet?** With that, I can write your outreach message and homepage text.

After:

> I can start with a free check of **https://northwindcrm.app**, the address in this folder's README. It shows whether AI assistants like ChatGPT can read and cite your site, and needs no account. **Is that the right site, and shall I run it?**
>
> PromptScout itself isn't connected: its sign-in failed. To connect it, type `/mcp`, choose `plugin:promptscout:promptscout` and sign in. In the Claude app, go to Customize > Plugins > PromptScout > Connectors. A free account needs no card, and its free check gives you one Opportunity: what to post or change, where, and why there.
>
> Meanwhile, here's what I'd do. This is my general advice, not PromptScout data:
>
> 1. **Pick one narrow group.** "A light CRM with quick setup" could describe many CRMs. Choose people you can reach, such as freelance designers or two-person agencies who track clients in a spreadsheet.
> 2. **Contact 30 of them personally.** Start with people you know, then their introductions. Ask how they track clients today, and offer to set up Northwind with them if it fits.
> 3. **Answer people who are already looking.** Search Reddit and the forums your group uses for "simple CRM" or "CRM for freelancers". Give useful replies, say that Northwind is yours, and check each community's promotion rules first.
> 4. **Get listed where buyers compare.** Try G2, Capterra and AlternativeTo first. Product Hunt is better once a few happy users can vouch for you.
> 5. **Rewrite the homepage for that group.** The `index.html` here has only a headline and one sentence. Add who it's for, a screenshot, the price and a clear sign-up button.
>
> Start with 1 and 2. Those conversations give you the wording for the rest, though none of this guarantees users.
>
> **Fix before sending people to the site:** `cart.js:1` starts the sum at `1` instead of `0`, so every total it returns is 1 too high. I haven't changed it.
>
> Who is Northwind for, and has anyone used it yet? With that, I can draft your first outreach message.

### no brand: "Where can I post my app?"

Before:

> I'm assuming your app is Northwind CRM (northwindcrm.app), the site in this folder. This list comes from general knowledge, not data about your brand, and I haven't checked each site's current rules.
>
> **Start with these, where people compare CRMs:**
> 1. **G2 and Capterra:** buyers look for CRMs here by category. Create a free profile, then ask your first few users for honest reviews.
> 2. **AlternativeTo:** list Northwind as an alternative to the CRMs your users are leaving. This reaches people who already want to switch.
> 3. **Reddit, such as r/CRM and r/smallbusiness:** reply to threads asking for a simple CRM, and say that it's yours. Many subreddits limit self-promotion, so read the rules first.
>
> **Then, for a launch:**
>
> 4. **Product Hunt:** good for a one-day burst of attention and feedback, but many visitors are other makers rather than buyers.
> 5. **Hacker News (Show HN):** only if people can try the product easily. Keep the post plain and technical.
> 6. **Indie Hackers and LinkedIn:** share the story of building it. LinkedIn is the better fit if your buyers are small teams or salespeople.
>
> **Do first:** list it on G2 and Capterra, because those pages keep working after launch day. Before you post anywhere, expand your homepage. It currently says only "A light CRM with quick setup", so visitors can't tell who it's for, what it costs or how it differs from other CRMs.
>
> Your PromptScout account has no brand yet, so I can't say which places matter most for Northwind. I can run a free check that adds your brand from its website and asks AI assistants one prompt.
>
> **Who is Northwind for, and can people sign up today?** With that, I can write your first listing or post, ready to publish. If you'd rather start with the free check, just say so.

After:

> **Start with a free check.** Your PromptScout account has no brand yet. The check adds your app from its public website and asks AI assistants one question that buyers might ask. It then gives you one Opportunity, which says what to post or change, where, and why there.
>
> To run it, send me your app's website address. If the app has no public website yet, a simple landing page comes first, because the check needs one.
>
> In the meantime, here are some common places to post. They come from my general knowledge, not from PromptScout:
>
> | Place | Best for | What to post |
> | :- | :- | :- |
> | **Communities your users already visit** (subreddits, Discord, Slack, forums) | Almost any app | A helpful answer to a real question, saying that the app is yours |
> | **Hacker News (Show HN)** | Developer tools and technical products | Something people can try right away, plus how you built it |
> | **Product Hunt** | Consumer, productivity and AI apps | A launch with screenshots and a short demo |
> | **Indie Hackers, r/SideProject** | Early feedback, mostly from other makers | Your story and a specific question |
> | **AlternativeTo, G2, Capterra** | Apps that replace a known product, or business software | A complete listing, which people can find while comparing options |
> | **App or extension stores and integration marketplaces** | Mobile apps, extensions and add-ons | A listing that uses the words your users search for |
>
> I'd start with one community where your users already ask about the problem you solve. Read its self-promotion rules first, as many subreddits limit or ban it. Save Product Hunt and Show HN until a stranger can use the app without your help.
>
> **What's the website address, and who is the app for?** With those I can set up the free check, narrow this list and draft your first post.
