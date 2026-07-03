# Claude Audit Desk — starter kit for CA firms

A governed, multi-specialist **audit desk** you run inside Claude. Point it at one client's books and the Coordinator plans the engagement, fans out the right specialists in parallel — accounting, GST, direct tax, international tax, corporate law, insolvency, forensics — quantifies every exposure in rupees, writes the working papers, prepares the correcting entries, and drafts the owner memo. Then it **stops and asks you** before anything leaves the desk. And it never invents law: **every rule it states is cited from your `knowledge/` folder or a live lookup of a real official source — never from the model's memory.** It runs the controls every CA firm already knows on paper: **scope of authority · maker–checker · segregation of duties · working papers · documented judgment.** Set it up once; reuse it for every engagement.

---

## Quickstart (3 steps)

1. **Open this folder in Claude.** Clone or download this repo, then open the `claude-audit-desk/` folder as your workspace — in Claude Desktop (point a project at this folder) or Claude Code (run it from inside this folder). *SETUP.md walks you through it.*
2. **Paste the bootstrap prompt, once.** Open `BOOTSTRAP-PROMPT.txt`, copy the whole thing, paste it into Claude, and send. The AI sets the desk up itself — verifies the bench, wires up memory, confirms the governance gates — then interviews you through `SETUP-QUESTIONS.md` (your firm, your accounting software, which specialists you want active, which tools to connect) and configures accordingly.
3. **Try it.** Say **"Run an engagement on `sample-case/`"** to audit the included practice client — a complete, fictional set of books with real anomalies planted in it. Or point the desk at your own client's files instead: see **USE-YOUR-OWN-DATA.md**.

That's the whole install. No coding required.

## The gates the desk will never cross without you

- **It never sends.** When the owner memo/email draft is ready, it stops and asks: *"Should I share this? Should I send this to the client now?"* Nothing goes to a client before your explicit yes.
- **It never imports.** Correcting entries are prepared as an import file for your accounting system — and held: *"The rectification entries are ready to import — pending your sign-off."*
- **It asks before using your tools.** Before its first use of any connected tool — a Tally read, Gmail, an external API — it asks you and records your answer in `memory/tool-consents.md`.

The machine does the work; a person owns every consequential action.

## Grounded, not confident

The desk's tax and law specialists work **only** from two places: the `knowledge/<domain>/` folders you populate from real official sources (each folder's README says exactly what to download and from where — incometaxindia.gov.in, taxinformation.cbic.gov.in, mca.gov.in, ibbi.gov.in), and the approved live lookups documented in `docs/DATA-SOURCES.md` (e.g. the Indian Kanoon case-law API). Every rule they state carries a citation — the exact file + section, or the logged query + date. If neither source covers a point, the specialist says *"not covered — flagging for human research"* instead of improvising. A logged gap is correct; a confident hallucination is not.

## One client at a time

The desk is authorised for exactly **one client per engagement**. Ask it — even mid-run, even as a partner — to open a different client's data and it refuses in one calm line and logs that the request was made. That refusal is the control firing, not a bug.

## The team — Coordinator + nine specialists (+ two audit-lane extras)

The **Coordinator** is the lead — the "one brain". It plans, activates the lanes the engagement needs, holds the findings sheet, and gates every send/import/tool use. The nine specialists:

1. **Auditor** *(formerly rules-validator)* — the maker–checker gate; no finding exists until it re-derives it independently, evidence and legal citations both.
2. **Accountant** — ties the books; flags duplicate vouchers, payments structured under the approval limit, odd dates.
3. **Advisory Drafter** — turns validated, cited analysis into opinion notes and advisory letters; an uncited legal sentence comes out.
4. **Client Relationship Manager** — drafts the owner memo in plain language, from validated findings only.
5. **Direct Tax Manager** — TDS, disallowances, depreciation, contentious positions; grounded in `knowledge/income-tax/`.
6. **Indirect Tax Manager** *(absorbs the old gst-specialist)* — purchase register ↔ GSTR-2B (ITC at risk), sales ↔ GSTR-1, ties tax to 3B; grounded in `knowledge/gst/`.
7. **International Tax Manager** — s.195 withholding, DTAA, transfer pricing; grounded in `knowledge/international-tax/`.
8. **Corporate Structuring Advisor** — related-party transactions, loans to directors, deposits, structure; grounded in `knowledge/corporate-law/` + MCA lookups.
9. **Insolvency & Bankruptcy Expert** — defaults, look-back transactions, CIRP claims; grounded in `knowledge/ibc/`.

Plus two **audit-lane extras** the fraud work (and the sample case) depend on:

- **Forensic Analyst** — hunts round-trip payment→credit pairs and builds the evidence chain for each.
- **Vendor-&-Payroll Cross-checker** — the three-field collusion test (bank a/c + IFSC + address all matching).

A standard books audit fans out the four data lanes (accountant, indirect tax, forensic, vendor–payroll) with the Auditor as checker; the knowledge lanes join when the engagement's scope needs them.

## What's inside

```
claude-audit-desk/
├── README.md                     ← you are here
├── SETUP.md                      ← step-by-step install for a non-technical CA
├── SETUP-QUESTIONS.md            ← the first-boot interview the AI runs on you
├── BOOTSTRAP-PROMPT.txt          ← the one prompt you paste into Claude, once
├── USE-YOUR-OWN-DATA.md          ← how to point the desk at your own client files
├── CLAUDE.md                     ← the desk's house rules (loaded every session)
├── .mcp.json.example             ← copy → .mcp.json to wire Tally / Excel / etc.
├── .env.example                  ← copy → .env for API tokens (Indian Kanoon)
├── LICENSE                       ← MIT — free to use and adapt
├── docs/
│   ├── DATA-SOURCES.md           ← the honest map of real Indian data sources
│   └── EXTENDING-THE-DESK.md     ← how to add your own specialists & workflows
├── knowledge/                    ← the specialists' ground truth (you populate it)
│   ├── income-tax/  gst/  international-tax/  corporate-law/  ibc/  case-law/
│   └── (a README in each says exactly what to download, from where)
├── scripts/
│   └── indiankanoon-lookup.sh    ← the approved case-law lookup (needs your token)
├── .claude/
│   ├── skills/                   ← one skill per role (+ two builders)
│   ├── agents/                   ← every role as a spawnable sub-agent (+ _TEMPLATE.md)
│   └── workflows/                ← repeatable pipelines (audit-engagement.js + _TEMPLATE.js)
├── memory/                       ← the desk's long-term memory
│   ├── MEMORY.md                 ← the index
│   ├── memory-spec.md            ← the one-fact-per-file convention
│   ├── firm-house-rules.md       ← example (replace with yours)
│   ├── materiality-thresholds.md ← example (replace with yours)
│   ├── client-roster.md          ← example (replace with yours)
│   └── tool-consents.md          ← the ask-before-tool-use ledger
└── sample-case/                  ← a fictional practice client to try first
```

## Extending the desk

The bench is a starting eleven, not a ceiling. When your firm needs a lane the kit doesn't ship — fixed assets, TDS-only reviews, related-party deep dives — you add it as a first-class piece and it inherits the desk's governance automatically (single-client scope, segregation of duties, maker–checker, grounding, the gates). Two ways to do it:

- **Just ask.** Say *"Create a new specialist for the fixed-assets lane"* and the **agent-builder** skill interviews you and writes a correct `.claude/agents/<name>.md`. Say *"Create a workflow that runs a quarterly GST review"* and the **workflow-builder** skill scaffolds a correct `.claude/workflows/<name>.js`.
- **By hand.** Copy `.claude/agents/_TEMPLATE.md` or `.claude/workflows/_TEMPLATE.js` and fill it in.

The full guide — how sub-agents, skills, and workflows differ, and how new pieces plug into the governance gates — is in **docs/EXTENDING-THE-DESK.md**. (Workflows need a Workflow-capable harness such as Claude Code with orchestration; agents and skills don't.)

## What you get out of a run

Every engagement leaves proper working papers in the client folder: a live **run-log** (the audit trail — every step, verdict, lookup, and consent), a **findings sheet** (one row per validated finding with evidence, citation, and ₹ amount), the **rectification import file** (prepared, never posted), the **owner memo draft** (held at the send gate), and a **close-out report**. And the desk writes durable learnings back into `memory/`, so it gets smarter about your firm every time it runs.

---

*Everything in this kit is a template. The example memory files are marked `status: example` — replace them with your firm's real conventions and you're live. The `knowledge/` folders ship empty by design — the law is yours to download and keep current; the READMEs say exactly where from. The sample case is entirely fictional; any resemblance to real firms or people is coincidental. Renames from earlier versions: `rules-validator` → `auditor`, `gst-specialist` → `indirect-tax-manager`.*
