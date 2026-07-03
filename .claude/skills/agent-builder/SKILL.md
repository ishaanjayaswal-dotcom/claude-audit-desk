---
name: agent-builder
description: Scaffold a new first-class sub-agent for the desk. Use when the user says "create/add a new specialist (or sub-agent) for X", "I need an agent that does Y", or wants to extend the desk with a new lane. Interviews for the role, then writes a correct .claude/agents/<name>.md (and a matching skill if useful).
---

# Agent Builder — make a new specialist, correctly

Use this when the firm wants a **new sub-agent** on the desk (e.g. a fixed-assets reviewer, a TDS specialist, a related-party checker). Your job is to interview briefly for the role, then write a valid agent file that fits the desk's lanes and governance. Match the voice of the existing agents in `.claude/agents/`.

## Step 1 — Interview (keep it to a few questions)
Ask only what you need to write a clean agent:
1. **Role & trigger** — what is this specialist called, and *when* should the desk reach for it? (This becomes the `description` the router matches on — phrase it as a trigger, not a bio.)
2. **Lane** — exactly which files/folders may it touch (segregation of duties)? What must it never touch?
3. **Method** — what does it establish/tie first, then what is the core test it runs? What does it compute from raw rows?
4. **Two-source rule** — which two independent files must a finding appear in for this lane?
5. **Model/tools** — heavy judgment (opus), cheap mechanical reads (haiku), or inherit? Read-only (Read, Grep, Glob, Bash) or does it need more? Omit to inherit all.

If the user already gave enough, skip ahead — don't over-interview.

## Step 2 — Write `.claude/agents/<name>.md`
Copy the structure of `.claude/agents/_TEMPLATE.md` and the existing specialists. The file MUST be:

```
---
name: <kebab-name>            # matches the file name, unique
description: <when to use it — the router matches on this>
tools: Read, Grep, Glob, Bash # OPTIONAL — omit the line to inherit all tools
model: inherit                # OPTIONAL — sonnet | opus | haiku | inherit; omit to inherit
---
<system prompt: role, lane/scope, inputs, method, validation rule, what it returns>
```

Rules that keep it valid and consistent:
- `name` is kebab-case and matches the file name exactly.
- `description` is a **trigger** ("Use for the … lane of an audit engagement.").
- `tools` and `model` are optional — omit either line to inherit. Don't invent tool names.
- The body always covers: **Lane (segregation of duties)**, **Inputs you expect** (incl. what it reads from `memory/`), **Method**, **Validation rule** (the two-source rule for this lane; nothing is a finding until the Auditor passes it), and **What you return**.
- Keep the desk's discipline: computes from raw rows, quantifies in ₹, cites exact ids, respects the single-client scope and the gates.
- If the new role states rules of law, add a **Grounding** section: it works only from a `knowledge/<domain>/` folder and the approved lookups in `docs/DATA-SOURCES.md`, cites every rule (file + section, or lookup + date), logs every lookup, and says "not covered — flagging for human research" rather than answering from training memory. Create the knowledge folder with a README of real sources alongside the agent.

## Step 3 — Add a matching skill (optional but recommended)
If the role also deserves a reusable *method* document, create `.claude/skills/<name>/SKILL.md` with frontmatter `name` + `description` and a method body mirroring the agent. An agent and its skill should tell the same story — the skill is the how-to, the agent is the spawnable specialist.

## Step 4 — Wire it in
- If a workflow should call the new specialist, add an `agent(...)` line for it (or point the user to the **workflow-builder** skill).
- Tell the user the file you wrote, and remind them the new agent inherits the desk's gates and single-client scope automatically — nothing bypasses maker–checker.

## Step 5 — Report back
State: the file path(s) created, the `name`/`description`/`tools`/`model` you set, the lane, and one line on how the desk will now route to it.
