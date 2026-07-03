# Memory Index

This is the audit desk's long-term memory. Claude reads this index — and the files it points to — at the **start of every engagement**, and appends new durable facts here at the **end**. One fact per file, each with frontmatter. See `memory-spec.md` for the convention.

Seeded example files are marked `example` in their frontmatter — replace their contents with your firm's real values.

## Firm conventions
- [Firm house rules](firm-house-rules.md) — salutation/sign-off style, approval limit, working-paper conventions, reporting tone.

## Materiality
- [Materiality thresholds](materiality-thresholds.md) — the firm's default materiality and any per-client overrides.

## Clients
- [Client roster](client-roster.md) — the clients this desk is authorised to audit, with folder path, financial year, and engagement partner.

## Tool consents
- [Tool consents](tool-consents.md) — which connected tools (Tally MCP, Gmail, Excel MCP, Indian Kanoon API, …) the human has approved, for what use and scope. The desk asks before the first use of any tool not on this list.

## Recurring vendors
_(none yet — add one file per recurring/known vendor as they are cleared or flagged, e.g. `vendor-<name>.md`)_

## Past findings
_(none yet — add one file per material prior-year finding to carry forward, e.g. `finding-<client>-<fy>-<id>.md`)_

---

**How to update:** when an engagement teaches the desk something durable about the firm or a client — a house materiality override, a newly onboarded client, a recurring vendor cleared or flagged, a prior-year finding to carry forward — add or edit a one-fact file and link it under the right heading above. Keep facts atomic: one file, one fact.
