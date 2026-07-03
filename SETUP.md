# SETUP — stand up your audit desk (one time, ~20 minutes)

This kit turns Claude into a governed, multi-specialist audit desk for your firm — a Coordinator plus nine specialists (and two audit-lane extras). You run this setup **once**. After that, you reuse the desk for every engagement.

No coding required. If you can install an app and paste a paragraph, you can do this.

---

## Step 1 — Install Claude (the AI assistant)

You need an AI assistant that can read this folder as a workspace. This kit is built for **Claude**:

- **Claude Desktop** (simplest) — download from the official Anthropic website, install, and sign in with your firm's account. When you start a project/workspace, point it at **this folder**.
- **Claude Code** (for the more technical) — install the Claude Code CLI per Anthropic's instructions, then in a terminal run it from inside this folder.

Either way, the key is the same: **open THIS folder as the workspace** so Claude can see `CLAUDE.md`, the `.claude/skills/` folder, `knowledge/`, and `memory/`.

> Why this folder matters: `CLAUDE.md` is loaded automatically every session (the desk's house rules), the skills teach each specialist its job, `knowledge/` is the specialists' ground truth, and `memory/` is where the desk remembers your firm.

## Step 2 — Point the desk at this folder

Open the folder `claude-audit-desk/` as your workspace in Claude. You should see, alongside this file:

- `CLAUDE.md` — the desk's standing house rules
- `.claude/skills/` — the role skills (Coordinator + the nine + the two extras)
- `knowledge/` — six domain folders, each with a README saying what law to download
- `memory/` — the desk's long-term memory (with example files to replace)
- `BOOTSTRAP-PROMPT.txt` and `SETUP-QUESTIONS.md` — the one prompt you paste next, and the interview it runs
- `sample-case/` — a fictional practice client, ready to audit

## Step 3 — Paste the bootstrap prompt (once)

Open **`BOOTSTRAP-PROMPT.txt`**, copy the whole thing, and paste it into Claude in this workspace. Send it.

The AI will set the desk up **itself**: verify the bench and the knowledge folders, wire up the memory, confirm the governance gates — and then **interview you through `SETUP-QUESTIONS.md`**: your firm's details, which of the nine specialists you want active, which accounting software you use, where client data lives, and which tools to connect. Every answer maps to a concrete action; "later" is always a valid answer.

That's it — the desk is built.

## Step 4 — Do a practice run on the sample case

Before you touch real client data, run the desk once on the included practice client:

> **"Run an engagement on `sample-case/`."**

`sample-case/` is a complete, fictional set of books — day-book, registers, masters, bank statements — with realistic anomalies planted in it. You'll watch the full engagement end-to-end: the plan, the specialists fanning out, findings passing (or failing) the maker–checker gate, the working papers being written, and the desk **stopping to ask you** before anything is sent or imported. It's the safest way to learn what a run looks like.

## Step 5 — Ground the specialists (the knowledge folders)

Each knowledge-lane specialist answers law questions **only** from its `knowledge/<domain>/` folder or an approved lookup — never from the model's memory. The folders ship empty; populating one takes ~30–60 minutes in a browser:

1. Open the folder's `README.md` (e.g. `knowledge/gst/README.md`).
2. It lists the exact official pages — incometaxindia.gov.in, taxinformation.cbic.gov.in, mca.gov.in, ibbi.gov.in, the DTAA and OECD pages — and what to save from each.
3. Download the PDFs into the folder, date-stamped.

Do the lanes you practise in first; an empty folder just means that specialist will say "not covered — flagging for human research" (which is the point). The full research behind every source — what's a real API, what's download-only, what's commercial — is in **`docs/DATA-SOURCES.md`**.

## Step 6 — Connect your tools (optional, each ~5 minutes)

Copy `.mcp.json.example` to `.mcp.json`, keep only the servers you want, and delete the `_`-prefixed comment keys. Then, per tool:

### Tally (read your clients' books live)
1. In **TallyPrime**: `F1 > Settings > Connectivity > Client/Server configuration` → set **"TallyPrime acts as"** to **Both/Server**. This turns on Tally's local XML/HTTP gateway on port **9000** (licensed Tally only, not Educational mode).
2. Download the community **tally-mcp-server** (github.com/dhananjay1405/tally-mcp-server — by the author of the well-known tally-database-loader; it is a zip download, **not** an npm package). Claude Desktop users: the repo ships a one-click `.mcpb` extension — easiest route.
3. In `.mcp.json`, point the `tally` entry's path at the unzipped `dist/index.mjs`.
4. The desk can now pull trial balance, ledgers, P&L, and statements — **reads only until you consent otherwise**, and imports always stop at the import gate.

### Excel (working papers as real .xlsx)
1. Install **uv** (one command — see docs.astral.sh/uv).
2. Keep the `excel` entry in `.mcp.json` (`uvx excel-mcp-server stdio`). Done — no Excel installation needed.
3. If you skip this, the desk writes CSVs instead; everything still works.

### Gmail (drafting the owner memo into your mailbox)
- **Recommended:** the **first-party Gmail connector** in claude.ai / Claude Desktop — Settings → Connectors → Gmail. It can read, search, and **create drafts, but cannot send** — which matches the desk's send gate exactly. (This is configured in the app, not in `.mcp.json`.)
- A community Gmail MCP that *can* send exists (`@gongrzhe/server-gmail-autoauth-mcp`) — see `.mcp.json.example` for the honest caveats before choosing it.

### Indian Kanoon (case-law lookups)
1. Register at `api.indiankanoon.org/signup/` (₹500 free credit; prepaid after; free monthly quota available for verified non-commercial use).
2. Copy `.env.example` to `.env` and paste your token as `INDIANKANOON_API_TOKEN=…`.
3. Test: `scripts/indiankanoon-lookup.sh search "section 194C"`. There is no production Indian Kanoon MCP — this script IS the wiring, and the desk logs every call.

> **Governance note:** wiring a tool does not authorise it. The desk still asks before its first use of each tool (`memory/tool-consents.md`), and sending/importing always stops at the gates.

## Step 7 — Make it yours (5 minutes)

Edit the seeded files in `memory/` and set each one's `status:` from `example` to `active` (the bootstrap interview usually does this for you):

- `memory/firm-house-rules.md` — your firm name, approval limit, memo style, active bench.
- `memory/materiality-thresholds.md` — your materiality policy.
- `memory/client-roster.md` — the clients you're authorised to audit, each with its folder and financial year.
- `memory/tool-consents.md` — which tools the desk may use, and for what.

You can also just tell Claude these details in plain language — it will write them into the memory files for you.

---

## Running a real engagement (every time after setup)

1. Put a client's data in its own folder, e.g. `clients/<client-name>/FY25/` (day-book/accounting export, registers, masters, bank statements, financials). **`USE-YOUR-OWN-DATA.md` has the full folder layout and file checklist.**
2. Add that client to `memory/client-roster.md` (or tell Claude to).
3. In the workspace, say: **"Run an engagement on `clients/<client-name>/FY25/`."**

The desk will read its memory, post a plan naming the lanes it's activating, fan out those specialists, validate every finding (maker–checker, with legal citations checked), write the working papers, prepare the rectification entries, and draft the owner memo — then **stop and ask you** before sending anything or importing anything. You own the yes.

## The things the desk will NEVER do without you

- **Send** a client any email/memo — it drafts, then asks: *"Should I share this? Should I send this to the client now?"*
- **Import** correcting entries into your accounting system — it prepares the file and waits for your sign-off.
- **Use a connected tool for the first time** — it asks, and records your answer in `memory/tool-consents.md`.
- **State law it can't cite** — it flags the gap for human research instead.

And it audits **one client at a time**: ask it for a different client's data mid-engagement and it will refuse and log the request. That refusal is the control working, not a bug.
