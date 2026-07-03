# Extending the desk

The audit desk ships with the Coordinator, nine specialists, and two audit-lane extras — but it's built to grow. When your firm has a lane the starter kit doesn't cover — fixed assets, TDS-only reviews, related-party deep dives, inventory — you add it as a first-class piece, and it inherits the desk's governance automatically: single-client scope, segregation of duties, the grounding rule, and the gates. Nothing you add can bypass maker–checker.

You extend the desk in one of two ways: **by hand from a template**, or **by just asking Claude** (the builder skills scaffold the file for you). Both produce the same correct files.

---

## Agents vs. skills vs. workflows — the one-paragraph version

**Skill** — a *method*. `.claude/skills/<name>/SKILL.md` teaches one role how it does its job (its inputs, steps, validation rule). Claude loads it when the work matches its `description`. It's the how-to a role reads.

**Sub-agent** — a *specialist you spawn*. `.claude/agents/<name>.md` is a role that runs in its own context window, in its own lane, and reports findings back. The desk's router picks it by its `description`. Where a skill is knowledge, an agent is a worker you can fan out in parallel with others.

**Workflow** — a *repeatable pipeline*. `.claude/workflows/<name>.js` wires the agents together across named phases so a whole engagement runs the same way every time (plan → fan-out → validate → synthesise → gate). It needs a Workflow-capable harness; skills and agents don't.

Rule of thumb: capture *how a role works* as a **skill**, make it a **sub-agent** when you want to spawn it as a separate pair of hands, and write a **workflow** when you want the whole run to be one repeatable command.

---

## Add a new sub-agent

### Option A — ask the builder (easiest)
Just say, in the workspace:

> "Create a new specialist for the fixed-assets lane — it reconciles the fixed-asset register against the depreciation schedule and the ledger."

The **agent-builder** skill (`.claude/skills/agent-builder/`) interviews you briefly for the role, lane, method, and validation rule, then writes a correct `.claude/agents/<name>.md` (and a matching skill if useful). Done.

### Option B — by hand from the template
1. Copy `.claude/agents/_TEMPLATE.md` to `.claude/agents/<your-name>.md`.
2. Fill in the frontmatter and body. The format is:

   ```
   ---
   name: fixed-assets-reviewer          # kebab-case, matches the file name
   description: Reconciles the fixed-asset register against the depreciation
                schedule and the ledger; flags assets capitalised but never
                depreciated. Use for the fixed-assets lane of an audit engagement.
   tools: Read, Grep, Glob, Bash        # OPTIONAL — omit the line to inherit all tools
   model: inherit                       # OPTIONAL — sonnet | opus | haiku | inherit
   ---
   You are the Fixed-Assets Reviewer on the audit desk. ...
   (Lane · Inputs you expect · Method · Validation rule · What you return)
   ```

3. Keep the desk's discipline in the body: name the **lane** (which files it may touch, and that it touches nothing else), read thresholds from `memory/`, compute from raw rows, quantify in ₹, and state the **two-source rule** for that lane. Nothing is a finding until the Auditor re-derives it. If the new role states rules of law, ground it: it cites a `knowledge/<domain>/` file or an approved lookup for every rule, and says "not covered" rather than answering from memory.

`description` is what the router matches on — phrase it as *when to use this*, not a bio. `tools` and `model` are optional: omit either line to inherit from the desk.

---

## Add a workflow

### Option A — ask the builder
> "Create a workflow that runs a quarterly GST-only review: fan out the indirect-tax-manager per month, then validate."

The **workflow-builder** skill (`.claude/skills/workflow-builder/`) interviews you for the phases and agents, then writes a correct `.claude/workflows/<name>.js`.

### Option B — by hand from the template
1. Copy `.claude/workflows/_TEMPLATE.js` to `.claude/workflows/<your-name>.js`.
2. Fill in `meta` (a **pure object literal** — `name`, `description`, `phases`) and the `run(input)` body, using the runtime helpers `phase()`, `agent()`, `parallel()`, and `pipeline()`.
3. Keep a **maker–checker validate phase** and **end at the gate** — a workflow acts up to the gate, never through it.

See `.claude/workflows/README.md` for the helper reference and the working example `audit-engagement.js`. Workflows require a **Workflow-capable harness** (e.g. Claude Code with orchestration); if yours doesn't have it, drive the desk from chat via the Coordinator instead — the engagement runs exactly the same, just not as one command.

---

## How new pieces plug into the governance gates

Whatever you add inherits the controls in `CLAUDE.md` — you don't re-implement them:

- **Single-client scope** — a new agent is still authorised for one client per engagement; a request for another client's data is refused and logged.
- **Segregation of duties** — give every new specialist a clean lane. The one who *makes* a finding is never the one who *checks* it; the Auditor stays the separate pair of eyes.
- **Maker–checker** — a new agent's findings are still just *candidates* until the Auditor independently re-derives them. Route them through it (in a workflow, keep the validate phase).
- **The gates** — new work still stops at *"Should I share this? Should I send this to the client now?"* and *"The rectification entries are ready to import — pending your sign-off."* — and still asks before the first use of any connected tool (`memory/tool-consents.md`). No agent and no workflow sends or imports on its own.
- **Grounding** — if a new role states rules of law, it works only from a `knowledge/<domain>/` folder and the approved lookups in `docs/DATA-SOURCES.md`, cites every rule, and flags gaps instead of answering from memory. Add the knowledge folder (with a README of sources) alongside the agent.
- **Memory** — new specialists read the client's thresholds from `memory/` at the start and write durable learnings back at close, same convention as the rest.

Add the lane; the governance comes for free.
