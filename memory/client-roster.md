---
type: client
title: Client roster
status: example
updated: 2026-07-03
---

# Client roster (EXAMPLE — replace with your firm's)

> Seeded example. This is the list of clients the desk is **authorised** to audit. The Coordinator checks a new engagement against this roster before starting, and the single-client scope rule (see `CLAUDE.md`) means the desk works exactly one of these at a time and refuses anything outside the named client's folder.
>
> Replace the rows with your real clients and set `status: active`. Add a client here before pointing the desk at its folder.

| Client | Engagement folder | Financial year | Engagement partner | Approval limit | Notes |
|---|---|---|---|---|---|
| Sample case (fictional practice client) | `sample-case/` | as stated in the case files | — (practice run) | ₹2,00,000 (unless the case files say otherwise) | ships with the kit — keep for practice, remove when live |
| _Example Traders Pvt Ltd_ | `clients/example-traders/FY25/` | FY25 (Apr 2025–Mar 2026) | <partner name> | ₹2,00,000 | example row — remove |
| _Example Manufacturing Ltd_ | `clients/example-mfg/FY25/` | FY25 | <partner name> | ₹5,00,000 | example row — remove |

**Rule:** if a folder is not listed here, the desk is not authorised for it. Requests to open an unlisted or different client's data are refused and logged.
