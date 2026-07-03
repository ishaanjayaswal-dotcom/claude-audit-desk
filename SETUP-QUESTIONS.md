# SETUP-QUESTIONS — the first-boot interview

This is the interview the AI runs **once**, during bootstrap (the bootstrap prompt tells it to). Each answer maps to a concrete setup action, listed under the question. Answer in plain language — one line each is fine; "skip" and "later" are always acceptable answers, and the AI must record skipped items as open setup tasks instead of guessing.

The AI asks these conversationally (a few at a time, not a wall of text), writes the answers where each question says, and reports back what it configured and what remains open.

---

## A · The firm

**Q1. Firm name, city, and engagement partner name(s)?**
→ Write into `memory/firm-house-rules.md`; flip `status: example` → `active`.

**Q2. Default approval limit (₹) and your memo/sign-off style?**
→ `memory/firm-house-rules.md`.

**Q3. Planning and performance materiality policy?**
→ `memory/materiality-thresholds.md`; flip to `active`.

## B · The bench

**Q4. Which of the nine specialists do you want active from day one?**
(Auditor, Accountant, Advisory Drafter, Client Relationship Manager, Direct Tax Manager, Indirect Tax Manager, International Tax Manager, Corporate Structuring Advisor, Insolvency & Bankruptcy Expert — plus the two audit-lane extras, Forensic Analyst and Vendor-&-Payroll Cross-checker. Default: all of them; a small firm may park, say, international tax and IBC.)
→ Note the active bench in `memory/firm-house-rules.md`. Parked lanes stay installed but the Coordinator won't activate them until un-parked.

**Q5. For each active knowledge lane — do you want to populate its `knowledge/` folder now or later?**
(income-tax, gst, international-tax, corporate-law, ibc — each folder's README lists exactly what to download and from where.)
→ For "now": walk the user through that folder's README checklist. For "later": record an open task per folder. **Until a folder is populated, that specialist will answer "not covered by my knowledge folder" a lot — that is by design, not a bug.**

## C · Client data

**Q6. Which accounting software does the firm/your clients use — Tally, Zoho Books, Busy, something else, or plain exports?**
→ **Tally:** offer the Tally MCP setup (SETUP.md § Tally MCP; `.mcp.json.example` entry) — reads happen over TallyPrime's local XML/HTTP gateway (port 9000). → **Zoho/Busy/other:** no MCP wiring in this kit yet — use file exports into the client folder (USE-YOUR-OWN-DATA.md); optionally scaffold a specialist/workflow later. → **Plain exports:** nothing to configure; USE-YOUR-OWN-DATA.md covers the folder layout.

**Q7. Where will client data live — inside this workspace under `clients/<name>/FY<yy>/`, or an existing folder elsewhere?**
→ Inside: nothing to do. Elsewhere: record the path per client in `memory/client-roster.md` (the roster's folder column is the authority).

**Q8. Name the first client(s) to put on the roster (name, folder, FY, approval limit, partner).**
→ Rows in `memory/client-roster.md`; flip to `active`. No roster row, no engagement — that's the scope control.

## D · Lookups and connected tools

**Q9. Do you have an Indian Kanoon API token?** (Case-law lookups. Register at `api.indiankanoon.org/signup/` — ₹500 free credit, then prepaid; free monthly quota available for verified non-commercial use.)
→ **Yes:** put it in `.env` as `INDIANKANOON_API_TOKEN=…` (never in a tracked file); test with `scripts/indiankanoon-lookup.sh search "test"`; record consent scope in `memory/tool-consents.md`. → **No / later:** record as open task; specialists will flag case-law needs for human research instead.

**Q10. Should the desk be able to read/write Excel working papers directly (Excel MCP)?**
→ Yes: copy the `excel` entry from `.mcp.json.example` into `.mcp.json` (needs Python + uv; SETUP.md § Excel MCP). No: the desk writes CSVs instead — everything still works.

**Q11. Is Gmail connected in your Claude app (Settings → Connectors)?**
→ Yes: record in `memory/tool-consents.md` that Gmail is available and what it may be used for (the first-party connector can read/search/draft — it cannot send, which suits the send gate). No: memo drafts are written as files; you paste them into your mail client after the send gate.

**Q12. Any other tools to connect now (filesystem scope for Claude Desktop, a GSP API for GST data, an MCA data vendor)?**
→ Per tool: add/verify the source in `docs/DATA-SOURCES.md`, wire per SETUP.md, and seed a `memory/tool-consents.md` row.

## E · Consent defaults

**Q13. For each connected tool: may the desk use it without asking every time, and for what?**
(e.g. "Tally reads: always fine. Tally imports: ask every time. Indian Kanoon: fine per engagement. Gmail drafts: ask first.")
→ Record every answer as a row in `memory/tool-consents.md`; flip to `active`. Defaults if unanswered: **ask every time, for everything.** Regardless of any answer here, **sending to a client and importing entries ALWAYS stop at their gates.**

---

## After the interview

The AI must report: (1) what it wrote where (memory files flipped to active), (2) which tools are wired and which are open tasks, (3) which knowledge folders are populated vs empty, and (4) the reminder that the desk asks before first use of any connected tool, and never sends or imports without an explicit yes.
