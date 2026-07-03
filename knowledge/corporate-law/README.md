# knowledge/corporate-law/ — ground truth for the Corporate Structuring Advisor

Populate this folder from the official sources below. The Corporate Structuring Advisor states company law **only** from files here (or an approved lookup), with the exact file + section cited every time — and takes counterparty *facts* (directors, status, charges) from MCA lookups, never from assumption.

## What to download, and from where

### The law — MCA's official e-book portal
From **`https://www.mca.gov.in/content/mca/global/en/acts-rules/ebooks.html`** — MCA's e-book covers the acts it administers with rules, notifications and circulars, colour-coded amendments, and section-level PDF download. (mca.gov.in blocks bots; use your browser. India Code — `https://www.indiacode.nic.in` — is an alternative official source for the bare Acts.)

| Get | Save as |
|---|---|
| **Companies Act, 2013** (as amended) — at minimum the chapters you advise on: related-party transactions, loans/investments, deposits, share capital, directors | `companies-act-2013/` |
| **LLP Act, 2008** if you advise LLPs | `llp-act-2008.pdf` |
| Key rules: Companies (Meetings of Board) Rules, (Acceptance of Deposits) Rules, (Share Capital and Debentures) Rules — as your practice needs | `rules/` |
| MCA circulars/notifications changing thresholds (private-company exemptions etc.) | `notifications/` |

### Counterparty facts — MCA master data
- **Free, human-in-the-loop:** "View Company/LLP Master Data" at `https://www.mca.gov.in/content/mca/global/en/mca/master-data/MDS.html` — CIN, status (active/struck off), directors/signatories, capital, charges. No login for the basic view; **browser only** (the site blocks automation). Save relevant extracts into the client's engagement folder as `mca-extract-<company>.pdf` — the desk then cites the extract.
- **Bulk/offline:** the MCA **Company Master Data** dataset on `https://www.data.gov.in/catalog/company-master-data` via the free-key `api.data.gov.in` API — a periodic dump, good for enrichment, not a live registry substitute.
- **Programmatic + current (commercial):** Probe42, Attestr, SurePass, Tofler — real vendor APIs over MCA data. There is **no free public MCA API**; anyone who tells you otherwise is selling something. Details in `docs/DATA-SOURCES.md`.

## Live lookups that complement this folder

- **Indian Kanoon API** for company-law case law (NCLT/NCLAT coverage included) — see `knowledge/case-law/README.md`.

## Refresh habit

After each Companies (Amendment) Act or major MCA notification: re-download the affected chapters. Re-pull an MCA master-data extract at the start of any engagement where a counterparty's status matters — status changes.
