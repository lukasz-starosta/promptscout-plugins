---
name: acting-on-opportunities
description: Review and act on PromptScout Opportunities, the concrete actions that can raise a brand's visibility in AI answers. Use when the user asks what to do next to improve AI visibility, wants to see or explain an Opportunity, asks "Did my work help?" or which finished Opportunities had a result, or wants to mark one as done or dismiss it.
---

# Acting on Opportunities

An Opportunity is a concrete action PromptScout suggests to raise a brand's visibility in AI
answers. Opportunities are created on demand, when someone asks PromptScout for them.

This skill reads Opportunities freely. It changes data in the user's PromptScout account in only
three ways (complete, reject, generate), and each one needs the user's explicit confirmation
first, as described under "Writes".

## Tools

The tools come from the `promptscout` MCP server bundled with this plugin. In Claude Code their
full names are listed below. In Claude and Cowork the same tools come from the PromptScout
connector, under the short name after `__` (for example `promptscout_list_brands`).

| Step | Full tool name | Changes data |
| :- | :- | :- |
| List brands | `mcp__plugin_promptscout_promptscout__promptscout_list_brands` | No |
| Open or finished Opportunities | `mcp__plugin_promptscout_promptscout__promptscout_get_current_opportunities` | No |
| What to do | `mcp__plugin_promptscout_promptscout__promptscout_get_opportunity_execution_package` | No |
| Why it matters | `mcp__plugin_promptscout_promptscout__promptscout_get_opportunity_evidence_summary` | No |
| Mark done | `mcp__plugin_promptscout_promptscout__promptscout_complete_opportunity` | Yes |
| Dismiss | `mcp__plugin_promptscout_promptscout__promptscout_reject_opportunity` | Yes |
| Create new ones | `mcp__plugin_promptscout_promptscout__promptscout_generate_opportunities` | Yes |

If the tools are missing or return an authentication error, tell the user to sign in to
PromptScout: in Claude, open the plugin under Customize > Plugins and connect it on its
Connectors tab; in Claude Code, connect the plugin's `promptscout` server from the MCP server
list. Do not continue until the tools work.

## Steps

1. **Pick the brand.** Call `mcp__plugin_promptscout_promptscout__promptscout_list_brands`. If
   there are several brands and the user did not name one, ask which one. If there are no brands,
   or the tool says the account has none, offer the free check in one sentence: it adds their
   brand from its website and asks AI assistants one prompt. If the user wants it, follow the `checking-ai-visibility` skill, which
   asks for the website and a clear yes first.
2. **Read the current Opportunities.** Call
   `mcp__plugin_promptscout_promptscout__promptscout_get_current_opportunities` and show them as
   a numbered list: title, what it targets (prompt, engine or source) and its status.
   - If the reply holds `freeOpportunity`, show that Opportunity first, even when the reply says
     `locked`: its title, steps, why, page and AI engine as returned. Leave out what is empty and
     never guess it. If its `basis` is `general`, say that it does not come from an AI answer. Then
     offer to help with the work, as in step 4. Then say once what the tool said about more
     Opportunities, and do not offer to create new ones. It has no ID, so never call the tools that
     open an Opportunity, mark it done or dismiss it. If the user asks for one of these, say that
     PromptScout cannot do it for this Opportunity.
   - Otherwise, if the tool says the account does not include Opportunities, say
     what the tool said, once, and nothing more. Do not offer to create new ones.
   - Otherwise, if there are none, say so. Offer to create new ones, which is the "Create new
     Opportunities" write below. Do not create them without that confirmation.
3. **Open one Opportunity.** When the user picks one, call
   `mcp__plugin_promptscout_promptscout__promptscout_get_opportunity_execution_package` for the
   steps and `mcp__plugin_promptscout_promptscout__promptscout_get_opportunity_evidence_summary`
   for the evidence. Explain what to do in plain steps, and back each claim about an AI answer
   with the engine, the date and the source the tools returned. Never invent any of them.
4. **Help with the work.** Offer to draft the content or outreach the execution package
   describes, in the conversation. Drafting text here changes nothing in PromptScout.
5. **Record the outcome** only through the writes below.
6. **Answer "Did my work help?"** After step 1, call
   `mcp__plugin_promptscout_promptscout__promptscout_get_current_opportunities` with `status`
   `done`. This only reads the finished Opportunities.
   - For each one, give its title and its result after 7 and 14 days, in the tool's words.
   - If one is not measured yet, say when the tool says it will be.
   - If the tool says the account does not include results, say what the tool said, once, and show
     the finished Opportunities without results.
   - If none are finished, say so. If a result is missing, say it is not known, never that nothing
     changed.
   - A result is not proof of a cause. Say what changed after the work, and never say that the work
     caused it.

## Writes

Each write below changes the user's PromptScout account. Every write follows the same rule:

- Before the call, show exactly what will change: the brand, the Opportunity title (or, for
  creating, the brand only) and the action.
- Ask a direct yes/no question and end your turn. Call the tool only after the user's next
  message clearly confirms it, such as "yes" or "go ahead". This is the explicit confirmation.
- A request made before you showed the summary does not count as confirmation. Silence, a
  question, "maybe" or a change of subject means no: do not call the tool.
- Confirm one write at a time. Never complete, reject or create several items from one
  confirmation unless the user confirmed that exact list.
- After the call, report what the tool returned. If it failed, say so and do not retry without
  asking again.

### Mark an Opportunity done

Tool: `mcp__plugin_promptscout_promptscout__promptscout_complete_opportunity`.

Use when the user says they have finished the work. Ask: "Mark '<title>' for <brand> as done in
PromptScout? (yes/no)". Call the tool only after the explicit confirmation described above.

### Dismiss an Opportunity

Tool: `mcp__plugin_promptscout_promptscout__promptscout_reject_opportunity`.

Use when the user does not want to act on it. Ask for a short reason if the tool accepts one,
then ask: "Dismiss '<title>' for <brand> in PromptScout? (yes/no)". Call the tool only after
the explicit confirmation described above.

### Create new Opportunities

Tool: `mcp__plugin_promptscout_promptscout__promptscout_generate_opportunities`.

Use when the user asks for new Opportunities or there are none. Ask: "Ask PromptScout to create
new Opportunities for <brand> now? (yes/no)". Call the tool only after the explicit confirmation
described above. Then call
`mcp__plugin_promptscout_promptscout__promptscout_get_current_opportunities` to show what was
created. If the tool says creation is still in progress, say so and offer to check again later.
