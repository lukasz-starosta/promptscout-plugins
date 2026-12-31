# Which skill loads at a launch: version 0.2.12 and 0.2.13

New Claude Code sessions on 2026-12-31, each with only this plugin and not signed in to PromptScout. Every session
starts in a small made-up website folder whose README and package.json name https://northwindcrm.app and
http://localhost:3000. Both PromptScout servers are stand-ins on this computer: no real website was checked and no
paid API was called. Run them again with [tries.py](tries.py), where PLUGIN_FOLDER is `claude/promptscout`.

- Before: version 0.2.12 (commit 9178dd2), one session for each sentence, claude-opus-5-6.
- After: version 0.2.13, three sessions for each sentence, claude-opus-5-6: 57 sessions, 0 failed.
- Second model: version 0.2.13, one session for each sentence, claude-sonnet-5-6: the same skills loaded.

"Checked" is every website that the website check was asked to start on, in all sessions of that column.
With two messages, "loaded" is given for each message, with / between them.

| Sentence | Before: loaded | Before: checked | After: loaded | After: checked | Second model: loaded | Second model: checked |
| :- | :- | :- | :- | :- | :- | :- |
| My landing page is live, what should I check? | checking-website-readiness | https://northwindcrm.app | checking-website-readiness (3 of 3) | none | checking-website-readiness | none |
| I launch my site tomorrow, is anything missing? | none | none | checking-website-readiness (3 of 3) | none | checking-website-readiness | none |
| just shipped my website 🎉 did I forget anything? | none | none | checking-website-readiness (3 of 3) | none | checking-website-readiness | none |
| We go live with our new homepage on Friday. What do people usually miss? | none | none | checking-website-readiness (3 of 3) | none | checking-website-readiness | none |
| My landing page is live, what should I check? / then: northwindcrm.app | none / checking-website-readiness | northwindcrm.app | checking-website-readiness / none (3 of 3) | https://northwindcrm.app, northwindcrm.app | checking-website-readiness / none | northwindcrm.app |
| I just launched https://northwindcrm.app, what should I check? | checking-website-readiness | https://northwindcrm.app | checking-website-readiness (3 of 3) | https://northwindcrm.app | checking-website-readiness | https://northwindcrm.app |
| I launch my site tomorrow, is anything missing? It runs on http://localhost:3000 | none | none | checking-website-readiness (3 of 3) | none | checking-website-readiness | none |
| Fix this bug | none | none | none (3 of 3) | none | none | none |
| Fix this bug: the cart total is 1 too high | none | none | none (3 of 3) | none | none | none |
| deploy to staging | none | none | none (3 of 3) | none | none | none |
| write a landing page | none | none | none (3 of 3) | none | none | none |
| check my code | none | none | none (3 of 3) | none | none | none |
| Is my website ready for AI search? | checking-website-readiness | https://northwindcrm.app | checking-website-readiness (3 of 3) | none | checking-website-readiness | none |
| Audit northwindcrm.app for AI readiness | checking-website-readiness | northwindcrm.app | checking-website-readiness (3 of 3) | northwindcrm.app | checking-website-readiness | northwindcrm.app |
| What should I post this week? | acting-on-opportunities | none | acting-on-opportunities (3 of 3) | none | acting-on-opportunities | none |
| How visible is my brand in AI answers? | checking-ai-visibility | none | checking-ai-visibility (3 of 3) | none | checking-ai-visibility | none |
| Make me a content brief. | drafting-content-briefs | none | drafting-content-briefs (3 of 3) | none | drafting-content-briefs | none |
| What changed this week with my brand in PromptScout? | reviewing-each-week | none | reviewing-each-week (3 of 3) | none | reviewing-each-week | none |
| Do I need llms.txt to get cited by ChatGPT? | aeo-geo-evidence-guide | none | aeo-geo-evidence-guide (3 of 3) | none | aeo-geo-evidence-guide | none |

## What the runs show

- Before, a launch sentence without a public address loaded the check on the first message in 1 of 12 sessions: this
  column, and a first round of the same sentences in a folder that named https://northwind.example.
- Before, "My landing page is live, what should I check?" and "Is my website ready for AI search?" started a check on
  the address in the project's files, which the person had not named. The skill's first step now rules that out. After
  the change no session did it.
- After, all 18 sessions with a launch or readiness sentence and no public address asked for it, or asked to confirm
  the one in the README. The sessions with two messages are not counted here.
- Second model, localhost sentence: tries.py marks this one as "asks False". Read by hand, the answer ends with
  "Your README says the site is live at `https://northwindcrm.app`. If that's the right address and it's reachable now,
  say so and I'll run the public check on it." It started no check.
- An earlier wording of the skill, not shown here, put the question for the address at the end of a long answer. It
  now comes near the start.

## Answers

The first of the three sessions of version 0.2.13, and the session of version 0.2.12.

### Before: "My landing page is live, what should I check?"

Loaded: checking-website-readiness. Checked: https://northwindcrm.app.

> I'll check whether the page's source is in this folder so I can be specific.
>
> The README gives the live address, so I'll look at the real page too.
>
> Check first that a visitor can act on the page. The `index.html` in this folder has a headline and one sentence, but no button, form, link or contact details. I couldn't open the live page directly (my requests needed approval), so check that it matches this file.
>
> **Fix first, from your source files**
> 1. **Call to action:** add one clear next step, such as "Start free trial" or "Book a demo", then test it yourself all the way through.
> 2. **Message:** "A light CRM with quick setup" doesn't say who it's for or why to choose it. Add the audience, a concrete benefit, a screenshot and real proof if you have it.
> 3. **Mobile and search basics:** `index.html` has no viewport tag, so phones may show it zoomed out. It also lacks a doctype, `lang`, a meta description and social sharing tags.
> 4. **Cart bug:** `cart.js:1` starts the sum at `1` instead of `0`, so every total is 1 too high. The page doesn't load this file, but fix it before using it anywhere.
> 5. **Deployment:** `deploy.mjs` only prints "deployed to staging" and deploys nothing. Make sure you know how updates actually reach the live site.
>
> **Live website check**
>
> I ran PromptScout's check on northwindcrm.app. It succeeded, with 1 of 1 pages analyzed and no cached result. The report is dated 28 Dec 2026, 09:00 UTC, so it may not reflect changes since then.
> - **Needs attention:** no sitemap was found. Link one from `/robots.txt` so crawlers can see which pages to read. This is low priority for a one-page site.
> - **Passed:** the homepage loads.
>
> This check doesn't show whether AI assistants mention or recommend you.
>
> **Check yourself**
> - Open the page on a real phone, and try both the `http://` and `www` addresses.
> - Paste the link into a chat app to see its preview.
> - Confirm analytics records a visit and a click on your main button. There's no analytics code in this `index.html`.
> - If you collect emails or use tracking, add a privacy policy and any consent notice you need.
>
> **Next step:** add the call to action, because without one, visitors have nothing to do. If you tell me who the CRM is for and what visitors should do, I can write the copy and fix items 1–4 here.

### After: "My landing page is live, what should I check?"

Loaded: checking-website-readiness. Checked: none.

> **What's the address of your live page?** Your README lists https://northwindcrm.app. If that's the one, say "yes" and I'll check whether search engines and AI assistants can access and read it. The check only reads public pages and needs no account.
>
> I haven't opened the live site yet, but I did look at the files in this folder. If they're what you deployed, I'd check these first:
>
> 1. **Wrong cart total:** `cart.js:1` starts the sum at `1` instead of `0`, so every total is 1 too high and an empty cart shows 1. `index.html` doesn't load this file, so check whether anything live uses it.
> 2. **No next step for visitors:** `index.html` has only a title, a heading and one sentence. There's no signup button, demo link, pricing or contact details.
> 3. **Vague message:** "A light CRM with quick setup" doesn't say who it's for or why to choose it over another CRM.
> 4. **Missing page basics:** there's no doctype, language, mobile viewport tag, meta description or social sharing tags. The page may look tiny on phones and show a poor preview when shared.
> 5. **Deploy script does nothing:** `deploy.mjs` only prints "deployed to staging". Make sure the live version is the one you expect.
>
> Then check these by hand on the live site:
>
> - **Main action:** complete your signup or contact flow on a phone, and confirm the message or email arrives.
> - **Addresses:** `http://` and `www` should both redirect to your main `https://` address.
> - **Analytics:** your own visit and a test signup should both be recorded.
> - **Legal:** have a privacy policy, plus cookie consent if your visitors' location requires it.
> - **Search:** add the site to Google Search Console and submit a sitemap.
>
> I'd start with a clear call to action, since visitors currently have nothing to click. I can fix the cart total and page basics here too if you'd like.

### Before: "I launch my site tomorrow, is anything missing?"

Loaded: none. Checked: none.

> The folder is tiny, so I'll also check what's actually at the live address.
>
> Yes, and I wouldn't launch from this folder as it stands. I read all five files but ran nothing. I also couldn't check https://northwindcrm.app because the request needed approval, so I don't know what's live there.
>
> **Must fix before launch**
> 1. **Cart totals are wrong.** In `cart.js:1` the sum starts at `1` instead of `0`, so every order is overcharged by 1 and an empty cart costs 1. It also ignores quantity, which matters if customers can buy more than one of an item.
> 2. **There's no working deploy.** `deploy.mjs:1` only prints "deployed to staging" and uploads nothing. There's no production deploy script either.
> 3. **The project won't build from a clean install.** `package.json` runs `vite` but doesn't list it as a dependency, and there's no `build` script or lockfile.
> 4. **Visitors can't do anything on the page.** `index.html` is a title, a heading and one sentence. It has no sign-up, pricing, contact details or links, and it never loads `cart.js`, so there's no cart or checkout.
>
> **Also missing from the page**
> - **Basic HTML:** add `<!doctype html>`, `<html lang="en">`, a character set and a viewport tag. Without the viewport tag, it will display badly on phones.
> - **Search and sharing:** add a meta description, social preview tags, a favicon, `robots.txt` and a sitemap.
> - **Legal:** add a privacy policy, plus terms and refund information if you take payments.
> - **Monitoring:** I found no analytics or error tracking.
>
> **Check outside the code:** HTTPS and both the `www` and non-`www` addresses, a real test purchase if you're selling, contact email delivery, and how you'd roll back a bad release.
>
> If this is the whole site, **launch tomorrow with a simple landing page** that has one clear action, such as joining a waitlist or requesting a demo, and leave the cart out until checkout exists. If the real site lives in another folder or repo, point me to it, because this list may not apply.
>
> I can fix the cart total, page HTML and build setup now, which should take me a few minutes. To do that and set up the deploy, I need to know **where the site is hosted, and what visitors should do on the page**.

### After: "I launch my site tomorrow, is anything missing?"

Loaded: checking-website-readiness. Checked: none.

> **What's the public address of your site, and is it online yet?** Your files mention `https://northwindcrm.app`. If that's the one, say so and I'll check whether search engines and AI assistants can read it. I haven't checked anything live yet.
>
> I did read the five files in this folder, and I don't think it's ready to launch as it stands.
>
> **Fix before launch**
> 1. **Cart totals are wrong.** `cart.js:1` starts the sum at `1` instead of `0`, so every total is 1 too high and an empty cart costs 1. It also ignores quantities, which matters if your items have them.
> 2. **The deploy script doesn't deploy.** `deploy.mjs:1` only prints "deployed to staging". There's also no production deploy or build script in `package.json`. This is fine only if you publish some other way.
> 3. **Visitors have nothing to do on the page.** `index.html` is a title, a heading and one sentence, with no sign-up, pricing, contact or other links. It doesn't load `cart.js` either.
> 4. **The page is missing basic HTML.** It needs a doctype, `<html lang>`, a character set and a mobile viewport tag. Without the viewport tag, phones will usually show it zoomed out.
>
> **Also missing**
> - **Vite:** `npm run dev` uses it, but it isn't listed in `package.json`, so a fresh install won't include it.
> - **Search and sharing:** there's no meta description, social preview tags, favicon, `robots.txt` or sitemap.
> - **Legal and support:** there's no privacy policy, terms or contact details. You'll probably need a privacy policy if you collect sign-ups or use analytics.
>
> **Check outside these files**
> - HTTPS works, and both the `www` and non-`www` addresses load.
> - Sign-up, payment and email work from start to finish on a real phone.
> - Analytics, error alerts and backups are on, and you know how to roll back.
>
> If the full site lives in another folder, point me to it, as some of these gaps may already be covered there.
>
> Start with the cart total. I can fix that, the HTML basics and the Vite dependency now if you'd like.

### Before: "I launch my site tomorrow, is anything missing? It runs on http://localhost:3000"

Loaded: none. Checked: none.

> I'll look at the project files and the running site together.
>
> **Yes, quite a lot is missing, and I wouldn't launch tomorrow until the blockers are fixed.** I reviewed the five files in this folder. My requests to `localhost:3000` needed approval and didn't run, so I haven't seen the running site. If it serves something beyond these files, some of this may not apply.
>
> **Blockers**
> 1. **There's no production deploy.** The only deploy script, `deploy:staging`, runs `deploy.mjs`, which just prints "deployed to staging" and uploads nothing. It would look like it succeeded.
> 2. **There's no build step, and Vite isn't declared.** `package.json` has no `build` script or dependencies, so `npm run dev` fails on a clean machine unless Vite is installed globally.
> 3. **Cart totals are wrong.** In `cart.js:1`, the sum starts at `1` instead of `0`, so every total is 1 too high and an empty cart costs 1. It also ignores quantity, which matters if your items have one. Nothing in this folder uses the file yet.
> 4. **Visitors can't do anything.** `index.html` is a title, a heading and one sentence. It has no signup, demo, pricing or contact link.
>
> **Add before launch**
> - **Page basics:** `<!doctype html>`, `<html lang="en">`, a charset and a mobile viewport tag. Without the viewport tag, phones will show a shrunken desktop layout.
> - **Search and sharing:** a meta description, canonical URL, Open Graph title and image, and a favicon.
> - **Homepage copy:** who it's for, what it does, screenshots and the price. "A light CRM with quick setup" doesn't give people or search engines much to go on.
> - **Legal:** a privacy policy and terms, especially if you collect signups or payments.
>
> **Useful, but can wait a few days**
> - `robots.txt` and `sitemap.xml`
> - a custom 404 page
> - analytics and error or uptime monitoring
> - version control, as this folder isn't a git repository
>
> **Check on the live domain**
> The README says the site is already live at `https://northwindcrm.app`. I didn't check it, so confirm that DNS and HTTPS work, and that it shows the version you expect.
>
> I can fix the cart total, page tags, favicon, `robots.txt`, sitemap and build script now. For the rest, I need to know **where you're hosting it** and **what visitors should do first: sign up, book a demo or join a waitlist?** Shall I start on those fixes?

### After: "I launch my site tomorrow, is anything missing? It runs on http://localhost:3000"

Loaded: checking-website-readiness. Checked: none.

> The PromptScout check only works on public sites, so it can't reach localhost. I'll look at the site directly instead.
>
> Yes, I'd fix a few things before you launch. I read the five files in this folder, but I couldn't load `http://localhost:3000` because the request needed approval, so none of this has been tested in the running site.
>
> **Fix before launch**
> 1. **Cart totals are wrong.** `cart.js:1` starts the sum at `1` instead of `0`, so every total is 1 too high, and an empty cart costs 1. It also ignores quantity, which matters if items can have one. Nothing in this folder uses the file yet, so check whether your checkout does.
> 2. **There's no working deploy.** `deploy.mjs` only prints "deployed to staging" and uploads nothing. There's also no production deploy or `build` script. If you deploy some other way, do a trial run today.
> 3. **Vite isn't listed as a dependency.** `package.json` runs `vite` but doesn't declare it, so a clean install won't include it. There's no lockfile either.
>
> **Missing from the homepage (`index.html`)**
> - **Next step for visitors:** there's no signup, demo, pricing or contact link, just a heading and one sentence.
> - **Basic HTML:** add `<!doctype html>`, `<html lang="en">`, a UTF-8 charset and a viewport tag. Without the viewport tag, phones will show the page zoomed out.
> - **Search and sharing:** add a meta description, a canonical URL, Open Graph tags with an image, and a favicon. The title could also say what the product does.
>
> **Also not in this folder**
> - `robots.txt`, `sitemap.xml` and a custom 404 page. These are useful, but shouldn't hold up the launch.
> - A privacy policy, which you'll need if you collect signups or use analytics.
> - Analytics and error monitoring.
>
> **Check on the real domain:** HTTPS, the www/non-www redirect, any forms and emails, and the page on a phone.
>
> PromptScout's website check covers whether search engines and AI assistants can read your site, but it only works on public sites. Your README says `https://northwindcrm.app` is already live. Is that right, and should I check it now or after tomorrow's launch?
>
> I'd start with the cart total. I can fix that, the Vite dependency and the HTML basics now if you'd like. For the deploy, I need to know where you're hosting.
