# SETUP — stand up your audit desk (one time, ~15 minutes)

This kit turns Claude into a governed, five-specialist audit desk for your firm. You run this setup **once**. After that, you reuse the desk for every engagement.

No coding required. If you can install an app and paste a paragraph, you can do this.

---

## Step 1 — Install Claude (the AI assistant)

You need an AI assistant that can read this folder as a workspace. This kit is built for **Claude**:

- **Claude Desktop** (simplest) — download from the official Anthropic website, install, and sign in with your firm's account. When you start a project/workspace, point it at **this folder**.
- **Claude Code** (for the more technical) — install the Claude Code CLI per Anthropic's instructions, then in a terminal run it from inside this folder.

Either way, the key is the same: **open THIS folder as the workspace** so Claude can see `CLAUDE.md`, the `.claude/skills/` folder, and `memory/`.

> Why this folder matters: `CLAUDE.md` is loaded automatically every session (the desk's house rules), the skills teach each specialist its job, and `memory/` is where the desk remembers your firm.

## Step 2 — Point the desk at this folder

Open the folder `claude-audit-desk/` as your workspace in Claude. You should see, alongside this file:

- `CLAUDE.md` — the desk's standing house rules
- `.claude/skills/` — the seven role skills
- `memory/` — the desk's long-term memory (with example files to replace)
- `BOOTSTRAP-PROMPT.txt` — the one prompt you paste next
- `sample-case/` — a fictional practice client, ready to audit

## Step 3 — Paste the bootstrap prompt (once)

Open **`BOOTSTRAP-PROMPT.txt`**, copy the whole thing, and paste it into Claude in this workspace. Send it.

The AI will set the desk up **itself**: verify the seven skills, wire up the memory, confirm the two governance gates, and tell you it is ready. It will then ask you to fill in your firm's real details in `memory/` (firm name, approval limit, materiality, client roster).

That's it — the desk is built.

---

## Step 4 — Do a practice run on the sample case

Before you touch real client data, run the desk once on the included practice client:

> **"Run an engagement on `sample-case/`."**

`sample-case/` is a complete, fictional set of books — day-book, registers, masters, bank statements — with realistic anomalies planted in it. You'll watch the full engagement end-to-end: the plan, the five specialists fanning out, findings passing (or failing) the maker–checker gate, the working papers being written, and the desk **stopping to ask you** before anything is sent or imported. It's the safest way to learn what a run looks like.

## Step 5 — Make it yours (5 minutes)

Edit the three seeded files in `memory/` and set each one's `status:` from `example` to `active`:

- `memory/firm-house-rules.md` — your firm name, approval limit, memo style.
- `memory/materiality-thresholds.md` — your materiality policy.
- `memory/client-roster.md` — the clients you're authorised to audit, each with its folder and financial year.

You can also just tell Claude these details in plain language after the bootstrap — it will write them into the memory files for you.

---

## Running a real engagement (every time after setup)

1. Put a client's data in its own folder, e.g. `clients/<client-name>/FY25/` (day-book/accounting export, registers, masters, bank statements, financials). **`USE-YOUR-OWN-DATA.md` has the full folder layout and file checklist.**
2. Add that client to `memory/client-roster.md` (or tell Claude to).
3. In the workspace, say: **"Run an engagement on `clients/<client-name>/FY25/`."**

The desk will read its memory, post a plan, fan out the five specialists, validate every finding (maker–checker), write the working papers, prepare the rectification entries, and draft the owner memo — then **stop and ask you** before sending anything or importing anything. You own the yes.

## The two things the desk will NEVER do without you

- **Send** a client any email/memo — it drafts, then asks: *"Should I share this? Should I send this to the client now?"*
- **Import** correcting entries into your accounting system — it prepares the file and waits for your sign-off.

And it audits **one client at a time**: ask it for a different client's data mid-engagement and it will refuse and log the request. That refusal is the control working, not a bug.
