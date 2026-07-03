# Claude Audit Desk — starter kit for CA firms

A governed, five-specialist **audit desk** you run inside Claude. Point it at one client's books and it plans the engagement, fans out five specialists in parallel — accounting, GST, forensic, vendor–payroll cross-check, and a maker–checker validator — quantifies every exposure in rupees, writes the working papers, prepares the correcting entries, and drafts the owner memo. Then it **stops and asks you** before anything leaves the desk. It runs the five controls every CA firm already knows on paper: **scope of authority · maker–checker · segregation of duties · working papers · documented judgment.** Set it up once; reuse it for every engagement.

---

## Quickstart (3 steps)

1. **Open this folder in Claude.** Clone or download this repo, then open the `claude-audit-desk/` folder as your workspace — in Claude Desktop (point a project at this folder) or Claude Code (run it from inside this folder). *SETUP.md walks you through it.*
2. **Paste the bootstrap prompt, once.** Open `BOOTSTRAP-PROMPT.txt`, copy the whole thing, paste it into Claude, and send. The AI sets the desk up itself — verifies the seven roles, wires up memory, confirms the governance gates — and asks for your firm's details.
3. **Try it.** Say **"Run an engagement on `sample-case/`"** to audit the included practice client — a complete, fictional set of books with real anomalies planted in it. Or point the desk at your own client's files instead: see **USE-YOUR-OWN-DATA.md**.

That's the whole install. No coding required.

## The two gates the desk will never cross without you

- **It never sends.** When the owner memo/email draft is ready, it stops and asks: *"Should I share this? Should I send this to the client now?"* Nothing goes to a client before your explicit yes.
- **It never imports.** Correcting entries are prepared as an import file for your accounting system — and held: *"The rectification entries are ready to import — pending your sign-off."*

The machine does the work; a person owns every consequential action.

## One client at a time

The desk is authorised for exactly **one client per engagement**. Ask it — even mid-run, even as a partner — to open a different client's data and it refuses in one calm line and logs that the request was made. That refusal is the control firing, not a bug.

## The team (seven roles)

- **Coordinator** — plans, spawns the five specialists in parallel, holds the findings sheet, gates every send/import.
- **Accountant** — ties the books; flags duplicate vouchers, payments structured under the approval limit, odd dates.
- **GST Specialist** — purchase register ↔ GSTR-2B (ITC at risk), sales ↔ GSTR-1, ties tax to 3B.
- **Forensic Analyst** — hunts round-trip payment→credit pairs and builds the evidence chain for each.
- **Vendor-&-Payroll Cross-checker** — the three-field collusion test (bank a/c + IFSC + address all matching).
- **Rules Validator** — the maker–checker gate; no finding exists until it re-derives it independently.
- **Client Relationship Manager** — drafts the owner memo in plain language, from validated findings only.

## What's inside

```
claude-audit-desk/
├── README.md                     ← you are here
├── SETUP.md                      ← step-by-step install for a non-technical CA
├── BOOTSTRAP-PROMPT.txt          ← the one prompt you paste into Claude, once
├── USE-YOUR-OWN-DATA.md          ← how to point the desk at your own client files
├── CLAUDE.md                     ← the desk's house rules (loaded every session)
├── LICENSE                       ← MIT — free to use and adapt
├── docs/
│   └── EXTENDING-THE-DESK.md     ← how to add your own specialists & workflows
├── .claude/
│   ├── skills/                   ← one skill per role (+ two builders)
│   │   ├── coordinator/SKILL.md
│   │   ├── accountant/SKILL.md
│   │   ├── gst-specialist/SKILL.md
│   │   ├── forensic-analyst/SKILL.md
│   │   ├── vendor-payroll-crosscheck/SKILL.md
│   │   ├── rules-validator/SKILL.md
│   │   ├── client-relationship-manager/SKILL.md
│   │   ├── agent-builder/SKILL.md      ← scaffolds a new sub-agent for you
│   │   └── workflow-builder/SKILL.md   ← scaffolds a new workflow for you
│   ├── agents/                   ← the seven roles as spawnable sub-agents (+ _TEMPLATE.md)
│   └── workflows/                ← repeatable pipelines (audit-engagement.js + _TEMPLATE.js)
├── memory/                       ← the desk's long-term memory
│   ├── MEMORY.md                 ← the index
│   ├── memory-spec.md            ← the one-fact-per-file convention
│   ├── firm-house-rules.md       ← example (replace with yours)
│   ├── materiality-thresholds.md ← example (replace with yours)
│   └── client-roster.md          ← example (replace with yours)
└── sample-case/                  ← a fictional practice client to try first
```

## Extending the desk

The seven roles are a starting bench, not a ceiling. When your firm needs a lane the kit doesn't ship — fixed assets, TDS, related-party checks — you add it as a first-class piece and it inherits the desk's governance automatically (single-client scope, segregation of duties, maker–checker, the two gates). Two ways to do it:

- **Just ask.** Say *"Create a new specialist for the fixed-assets lane"* and the **agent-builder** skill interviews you and writes a correct `.claude/agents/<name>.md`. Say *"Create a workflow that runs a quarterly GST review"* and the **workflow-builder** skill scaffolds a correct `.claude/workflows/<name>.js`.
- **By hand.** Copy `.claude/agents/_TEMPLATE.md` or `.claude/workflows/_TEMPLATE.js` and fill it in.

The full guide — how sub-agents, skills, and workflows differ, and how new pieces plug into the governance gates — is in **docs/EXTENDING-THE-DESK.md**. (Workflows need a Workflow-capable harness such as Claude Code with orchestration; agents and skills don't.)

## What you get out of a run

Every engagement leaves proper working papers in the client folder: a live **run-log** (the audit trail), a **findings sheet** (one row per validated finding with evidence and ₹ amount), the **rectification import file** (prepared, never posted), the **owner memo draft** (held at the send gate), and a **close-out report**. And the desk writes durable learnings back into `memory/`, so it gets smarter about your firm every time it runs.

---

*Everything in this kit is a template. The example memory files are marked `status: example` — replace them with your firm's real conventions and you're live. The sample case is entirely fictional; any resemblance to real firms or people is coincidental.*
