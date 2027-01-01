# User flows

## Codex

### Install

1. In a terminal: `codex plugin marketplace add lukasz-starosta/promptscout-plugins`.
2. `codex plugin add promptscout@promptscout`. Codex installs six skills and two servers. It asks for no sign-in.

### Website check, without an account

1. Start a new Codex chat and type `$promptscout:checking-website-readiness example.com`, with your own website.
2. The skill calls `https://check.promptscout.app/mcp`, which has no sign-in, and lists each problem with its
   place, fix and reason.
3. If that server is not connected, the skill says so and stops.

### Sign-in

1. In a terminal: `codex mcp login promptscout`. The browser opens PromptScout's **Log in** page.
2. Log in. Without an account, choose **Sign up**: the link keeps the way back to the approval screen.
3. On the approval screen, press **Allow**. On the Free plan you can enter your website there, which starts the
   free check.
4. The browser returns to Codex. Start a new Codex chat.

### First skill, with an account

1. Type `$promptscout:acting-on-opportunities What should I post this week?`
2. With an open Opportunity, the skill names what to post or change, where and why, and does one with you.
3. Without a brand, it offers the free check and waits for a yes.
4. Not signed in, it gives the sign-in command and offers the website check.
5. Asked "Where can I post my app?", "How do I get my first users?" or "Promote my app" in state 3 or 4, it
   opens with that free check and says in one sentence what comes next.
