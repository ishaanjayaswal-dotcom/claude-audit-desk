---
type: consent
title: Tool consents
status: example
updated: 2026-07-03
---

# Tool consents (EXAMPLE — the desk maintains this)

> Before the desk's **first** use of any connected tool — a Tally MCP read or import, Gmail, the Excel MCP, an external API such as Indian Kanoon — it checks this file. If consent for that tool and use is not on record, it **stops and asks**: *"May I use \<tool\> to \<purpose\> for this engagement?"* — and records the answer here. A remembered "always allowed for reads" is honoured; **sends and imports always stop at their gates regardless of anything recorded here.**

| Tool | Use | Consent | Scope | Granted by | Date |
|---|---|---|---|---|---|
| _example:_ Tally MCP | read trial balance / ledgers | yes | always (reads only) | CA <name> | 2026-07-03 |
| _example:_ Tally MCP | import/post vouchers | ask every time | per import, at the import gate | — | — |
| _example:_ Indian Kanoon API | case-law search (paid per query) | yes | this engagement only | CA <name> | 2026-07-03 |
| _example:_ Gmail | read client thread / create draft | not yet asked | — | — | — |
| _example:_ Gmail | send | NEVER without the send gate | — | — | — |

**Convention:** one row per tool + use. `Scope` is one of: `this engagement only`, `always (reads only)`, `ask every time`. Rows marked "example" are seeds — the desk replaces them with real answers as they are given, and flips this file's `status` to `active` at first real consent.
