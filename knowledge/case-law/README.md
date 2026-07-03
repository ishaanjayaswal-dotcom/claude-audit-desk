# knowledge/case-law/ — saved judgments + the Indian Kanoon lookup

This folder holds the **specific judgments an engagement relies on** (downloaded PDFs/text, one file per case), and this README documents the desk's approved **live case-law lookup**: the Indian Kanoon API. Between the two, no specialist ever quotes a case from training memory.

## The Indian Kanoon API (verified — the desk's primary live lookup)

Indian Kanoon (`indiankanoon.org`) runs a real, documented, token-authenticated REST API. It covers the Supreme Court, all High Courts, District Courts, and tribunals **including ITAT and NCLT/NCLAT**, plus Central Acts and Rules.

- **Docs:** `https://api.indiankanoon.org/documentation/` · **Sign-up:** `https://api.indiankanoon.org/signup/`
- **Auth:** HTTP header `Authorization: Token <your-token>` (get the token by registering; keep it in `.env`, never in this repo)
- **Endpoints** (requests are POST; JSON responses):
  - Search: `https://api.indiankanoon.org/search/?formInput=<query>&pagenum=<n>`
  - Full document: `https://api.indiankanoon.org/doc/<docid>/`
  - Query-relevant fragments (ideal for grounding): `https://api.indiankanoon.org/docfragment/<docid>/?formInput=<query>`
  - Metadata: `https://api.indiankanoon.org/docmeta/<docid>/` · Original court copy: `https://api.indiankanoon.org/origdoc/<docid>/`
- **Cost (prepaid, ₹):** ~₹0.50/search page, ₹0.20/document, ₹0.05/fragment, ₹0.02/metadata. ₹500 free credit on sign-up; verified non-commercial users can apply for a free monthly quota. Budget accordingly — it is cheap per query, not free.

### How the desk calls it
There is **no production-grade Indian Kanoon MCP server today** (one hobby repo exists — see `docs/DATA-SOURCES.md` — but it is unmaintained; don't build your practice on it). The honest, simple wiring is the small fetch script shipped at `scripts/indiankanoon-lookup.sh`:

```bash
scripts/indiankanoon-lookup.sh search "section 194C works contract ITAT"
scripts/indiankanoon-lookup.sh doc 1766147
scripts/indiankanoon-lookup.sh fragment 1766147 "works contract"
```

It reads `INDIANKANOON_API_TOKEN` from the environment or `.env`. Specialists log every call (query, date, docid) in the run-log and cite the docid in the finding.

## Bulk corpora for a local knowledge base (free, verified)

If the firm wants judgments **offline**, two official-grade open-data buckets exist on the AWS Open Data registry (CC-BY-4.0, no AWS account needed — use `aws s3 ... --no-sign-request`):

- **Indian High Court judgments** (25 HCs, PDFs + metadata): `https://registry.opendata.aws/indian-high-court-judgments/`
- **Indian Supreme Court judgments** (1950–2025): `https://registry.opendata.aws/indian-supreme-court-judgments/`

Pull the years/benches you practise in — the full corpus is ~1 TB; don't mirror it all.

## What NOT to automate

itat.gov.in, judgments.ecourts.gov.in, and sci.gov.in are official and free but **captcha-protected search portals** — for a human with a browser, not for the desk. Download specific orders manually when needed; get the same content programmatically via Indian Kanoon.

## Saving a case here

One file per judgment, named `<court>-<year>-<parties-short>.pdf` (e.g. `itat-mum-2024-xyz-v-dcit.pdf`), plus a one-line note of why it was saved. The specialist cites the file; the Auditor can re-open it.
