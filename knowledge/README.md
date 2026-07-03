# knowledge/ — the desk's ground truth

This folder is **why the desk doesn't hallucinate law**. Each knowledge-lane specialist (direct tax, indirect tax, international tax, corporate structuring, insolvency) is instructed to state a rule of law **only** from (1) the files in its `knowledge/<domain>/` folder or (2) an approved live lookup listed in `docs/DATA-SOURCES.md` — and to cite the exact file + section (or lookup + date) for every rule. If neither covers a point, the specialist says so and asks, instead of answering from the model's training memory.

The kit ships these folders **empty except for a README each**, because the law is yours to keep current — and because redistributing some sources isn't ours to do. Each README tells you exactly **what to download and from where** (real, verified official sources — see `docs/DATA-SOURCES.md` for the full research). Populating a folder takes ~30–60 minutes once; refreshing it is a monthly habit.

```
knowledge/
├── income-tax/          ← Income-tax Act (1961 AND 2025), Rules, circulars, notifications
├── gst/                 ← CGST/IGST Acts, Rules, rate notifications, circulars
├── international-tax/   ← DTAA texts per country, OECD TPG & MTC, MLI positions, safe harbour
├── corporate-law/       ← Companies Act 2013, LLP Act, key rules, MCA extracts
├── ibc/                 ← IBC 2016 + amendments, IBBI regulations, key orders
└── case-law/            ← saved judgments + how to use the Indian Kanoon API
```

## The three rules

1. **A specialist cites or it doesn't speak.** Every rule of law in a finding or advisory carries the file + section (e.g. `knowledge/gst/cgst-act.pdf, s.17(5)(b)`) or the logged lookup (e.g. `Indian Kanoon search "194C works contract", 2026-07-03, doc 12345`). The Auditor rejects uncited legal statements.
2. **Gaps are said out loud.** "Not covered by my knowledge folder or approved lookups — flagging for human research" is a *correct* answer. A confident answer from training memory is a wrong one, even when it happens to be right.
3. **Date every file.** When you download a source, keep the version/date in the filename or a one-line note (e.g. `cgst-act-as-amended-2026-03.pdf`). Law changes; the desk should know how stale its ground truth is, and say so.

## Populating a folder

Most official Indian sources are **websites, not APIs** — and several (incometaxindia.gov.in, mca.gov.in) actively block automated fetching. So the workflow is honest and manual: open the URLs in each README **in your browser**, download the PDFs/pages, drop them in the folder. Text-searchable PDFs and HTML are best (the desk greps them); scanned images are worst.

Live lookups (Indian Kanoon API, MCA master data, GSP APIs) complement the folders for what changes daily — see `docs/DATA-SOURCES.md` for what's real, what it costs, and how to wire it in.
