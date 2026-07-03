# Memory convention — how the desk remembers

The audit desk keeps a small, durable memory so it carries the firm's conventions, client list, house thresholds, recurring vendors, and past findings **across sessions**. This file defines the format. It is deliberately simple: plain markdown files, one fact each.

## The rules

1. **One fact per file.** A file holds a single durable fact (a house rule, one client, one recurring vendor, one prior-year finding). Small files are easy to read, edit, and cite.
2. **Frontmatter on every file.** Each memory file starts with YAML frontmatter:
   ```
   ---
   type: firm-convention | materiality | client | vendor | finding | consent
   title: short human title
   status: active | example | archived
   updated: YYYY-MM-DD
   ---
   ```
   `status: example` marks the seeded samples shipped with the kit — replace them with real values. `status: archived` keeps history without the desk acting on it.
3. **`MEMORY.md` is the index.** Every memory file is linked from `MEMORY.md` under the right heading. If it is not in the index, the desk will not reliably find it.
4. **Read at the start, write at the end.** At the **start** of every engagement the Coordinator reads `MEMORY.md` and the files it indexes, and applies the relevant facts (this client's approval limit, materiality, known vendors, prior findings). At the **end**, it appends durable, client-specific learnings as new one-fact files and links them in the index.
5. **Durable only.** Memory holds things true across engagements — not the working papers of a single run (those live in the client folder). If it will not matter next time, it does not go in memory.

## File-naming suggestions
- Firm conventions: `firm-house-rules.md`, `firm-<topic>.md`
- Materiality: `materiality-thresholds.md`
- Clients: `client-roster.md` (or one file per client: `client-<name>.md`)
- Recurring vendors: `vendor-<name>.md`
- Past findings: `finding-<client>-<fy>-<id>.md`

## What NOT to store
- Raw client data or full ledgers (those stay in the client engagement folder).
- Anything you would not want carried into the next session.
- Conclusions that were never validated — memory carries validated findings only.
