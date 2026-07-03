# DATA-SOURCES — the real sources behind each specialist

This is the desk's honest map of **what actually exists** for grounding each knowledge lane: official websites you download into `knowledge/`, real public APIs, commercial APIs, and MCP servers that genuinely exist (vs ones a firm would have to build). Everything below was verified against the live sources in July 2026; anything we could not verify is flagged. **No invented endpoints.**

Legend — how you integrate each source:
- **Download** → save into `knowledge/<domain>/` (the folder README says exactly what); the desk cites the file.
- **API** → the desk calls it live (with your key), logs every call, cites the result.
- **MCP** → a Model Context Protocol server you add to `.mcp.json` (see `.mcp.json.example`).
- **Commercial** → real, but you pay a vendor.

A recurring, important pattern: **most official Indian legal sources are bot-hostile websites, not APIs.** incometaxindia.gov.in and mca.gov.in return HTTP 403 to automated fetchers; itat.gov.in, judgments.ecourts.gov.in and sci.gov.in are captcha-gated; taxinformation.cbic.gov.in has a TLS-chain quirk. That is why the kit's grounding model is *download-into-knowledge-folder first, live API second* — it is the honest architecture, not a compromise.

---

## Income tax (Direct Tax Manager → `knowledge/income-tax/`)

| Source | What it provides | Access | Auth | How to wire it in |
|---|---|---|---|---|
| `incometaxindia.gov.in/income-tax-act` | Income-tax Act, 1961, section-wise as amended | Official website (403 to bots — use a browser) | none | **Download** into `knowledge/income-tax/` |
| `incometaxindia.gov.in/income-tax-act-2025` | **Income-tax Act, 2025** (536 sections; governs tax years from 1 Apr 2026) + transition FAQs | Official website | none | **Download** — keep BOTH Acts + the section mapping |
| `incometaxindia.gov.in/all-rules`, `/circulars`, `/notifications` | IT Rules (1962 + 2026), CBDT circulars & notifications | Official website | none | **Download**, refresh monthly |
| e-filing APIs — `incometax.gov.in/iec/foportal/api-specifications` | Real REST specs: ERI login, prefill, submit ITR, e-verify, PAN verification | API, **restricted** to registered ERIs (Type-2) with taxpayer consent | ERI registration | **Commercial** territory (register as ERI, or use an ERI-backed vendor like ClearTax/KDK). Not needed for the desk's core work |
| API Setu — `apisetu.gov.in` (PAN collection at `directory.apisetu.gov.in/api-collection/pan`) | Official PAN verification APIs | API, free registration but consumer approval + use case required | API key | **API** (the closest thing to an official public PAN API) |

**No public API exists for the income-tax law texts.** Download is the only way — which is fine: the Act changes slowly, circulars monthly.

## GST (Indirect Tax Manager → `knowledge/gst/`)

| Source | What it provides | Access | Auth | How to wire it in |
|---|---|---|---|---|
| `taxinformation.cbic.gov.in` | **The canonical CBIC portal**: CGST/IGST Acts, Rules, rate notifications (1/2017 & 11/2017-CT(R) as amended), circulars, instructions — all PDF | Official website (TLS-chain quirk for strict clients — use a browser) | none | **Download** into `knowledge/gst/` |
| `cbic-gst.gov.in` | Legacy portal — its rate pages now redirect to the above | Official website | none | **Don't build on it** |
| `developer.gst.gov.in/apiportal` | Official GSTN API documentation (returns, ledgers, e-invoice, registration) | Docs public; **production access only via GSPs** | GSP licence keys | **Commercial** — via a GST Suvidha Provider (ClearTax, MasterGST, Cygnet; ~60 empanelled, list at `gstn.org.in/gsp-ecosystem`) |
| `services.gst.gov.in/services/searchtp` | Free GSTIN search (name, status, registration) | Official website, **captcha-gated** | none | Human-in-browser only. Programmatic GSTIN verification = commercial (GSP resellers, e.g. Appyflow, ClearTax) |
| `rehan1020/MCP-India-Stack` (GitHub) | MCP server: GSTIN/PAN/TAN **structural/checksum validation**, HSN/SAC lookup, tax calculators — fully offline | **MCP** (real, maintained, v0.4.x) | none | Optional MCP. Honest caveat: checksum validation only — it does **not** verify live registration status |

The client's own GSTR-1/2B/3B are portal downloads into the *client's* `registers/` folder — that part of the desk already works with no API.

## Case law (all knowledge lanes → `knowledge/case-law/`)

| Source | What it provides | Access | Auth | How to wire it in |
|---|---|---|---|---|
| **Indian Kanoon API** — `api.indiankanoon.org` | Search + full text: SC, all HCs, District Courts, tribunals **incl. ITAT, NCLT/NCLAT**, Central Acts/Rules. Endpoints: `/search/`, `/doc/<id>/`, `/docfragment/<id>/`, `/docmeta/<id>/`, `/origdoc/<id>/` (POST requests) | **Real public API**, commercial prepaid (~₹0.50/search page, ₹0.05/fragment; ₹500 free credit; free non-commercial quota on application) | `Authorization: Token <key>` (register at `api.indiankanoon.org/signup/`) | **API** — via the shipped `scripts/indiankanoon-lookup.sh`. Docs: `api.indiankanoon.org/documentation/` |
| Indian Kanoon MCP | One community repo exists (`deveshmaster/Indian-Kanoon-MCP-Server`, Python, wraps the 5 endpoints) | **MCP, but effectively unmaintained** (0 stars, single commit, mid-2025) | your own IK token | Honest verdict: **a production Indian Kanoon MCP does not exist today** — use the fetch script, or build a thin MCP over the 5 documented endpoints if you want one |
| AWS Open Data — `registry.opendata.aws/indian-high-court-judgments/` and `/indian-supreme-court-judgments/` | Bulk judgment corpora: 25 High Courts (PDFs + metadata, ~1 TB) and SC 1950–2025. CC-BY-4.0 | **Free public S3 buckets**, no AWS account (`--no-sign-request`) | none | **Download** targeted years/benches for an offline knowledge base |
| `itat.gov.in/judicial/tribunalorders` | ITAT orders search | Official website, **captcha + CSRF** | none | Human-in-browser download of specific orders; programmatic ITAT access via Indian Kanoon |
| `judgments.ecourts.gov.in`, `www.sci.gov.in` | eSCR/HC/District judgments; SC judgments | Official websites, **captcha-gated** | none | Don't automate; use IK API or the AWS corpora |

## Company / MCA (Corporate Structuring Advisor → `knowledge/corporate-law/`)

| Source | What it provides | Access | Auth | How to wire it in |
|---|---|---|---|---|
| MCA e-book — `mca.gov.in/.../acts-rules/ebooks.html` | Companies Act 2013, LLP Act 2008 + rules/notifications/circulars, amendment-tracked, section-level PDFs | Official website (403 to bots — use a browser) | none | **Download** into `knowledge/corporate-law/` (India Code `indiacode.nic.in` is the alternative for bare Acts) |
| MCA "View Company/LLP Master Data" — `mca.gov.in/.../master-data/MDS.html` | Free lookup: CIN, status, directors/signatories, capital, charges | Official website, free, **browser-only** (bot-blocked) | none | Human lookup; save the extract into the client folder, desk cites the extract. **There is no public MCA API** |
| data.gov.in — `data.gov.in/catalog/company-master-data` via `api.data.gov.in` | MCA company-master bulk dataset (periodic dump) | **Real public API**, free key on registration | data.gov.in API key | **API** for offline enrichment — not a live-registry substitute |
| Probe42 (`apiportal.probe42.in`), Attestr, SurePass, Tofler | Programmatic, current MCA data (company 360, director data, monitoring) | **Commercial** APIs (all four verified real) | vendor keys | **Commercial**, when the firm needs live programmatic registry data. (Zauba Corp: website exists; a public developer API could **not** be verified) |

## IBC (Insolvency & Bankruptcy Expert → `knowledge/ibc/`)

| Source | What it provides | Access | Auth | How to wire it in |
|---|---|---|---|---|
| `ibbi.gov.in/legal-framework/act` (+ Rules/Regulations/Circulars/Notifications tabs) | IBC 2016 + every amendment Act (verified through 2026), CIRP/liquidation regulations, circulars | Official website, free PDFs, **no API** | none | **Download** into `knowledge/ibc/` |
| `ibbi.gov.in/orders/nclt` | 31,000+ NCLT orders, filterable, PDF (facilitation copies) | Official website | none | **Download** specific orders per engagement |
| `nclt.gov.in` (order/judgment search), `nclat.nic.in` (daily orders) | Authoritative tribunal orders + case status | Official websites, search-only, no API | none | Human-in-browser; cite the downloaded PDF |

## International tax / DTAA (International Tax Manager → `knowledge/international-tax/`)

| Source | What it provides | Access | Auth | How to wire it in |
|---|---|---|---|---|
| `incometaxindia.gov.in/dtaa` (+ `/treaty-comparison`) | Every Indian tax treaty, per-country pages; official comparison tool | Official website (403 to bots — use a browser) | none | **Download** the treaties your clients need |
| OECD — TPG 2022, Model Tax Convention 2017, MLI page + signatories/positions | Transfer Pricing Guidelines (659 pp), MTC, MLI text + India's position (deposited 25 Jun 2019), MLI Matching Database | **Free official PDFs** on oecd.org (not paywalled) | none | **Download** |
| `incometaxindia.gov.in/transfer-pricing` + Rules/Notifications | Indian TP rules; Safe Harbour Rules 10TA–10TG (latest: CBDT Notification 21/2025, threshold ₹300 crore) | Official website | none | **Download** |

## Tool MCPs (the desk's hands — see `.mcp.json.example`)

| Tool | What exists | Access | How to wire it in |
|---|---|---|---|
| **Tally** | `dhananjay1405/tally-mcp-server` (GitHub) — Node.js, 19 tools (trial balance, P&L, ledgers, stock, statements, ledger create/update), actively maintained (v7.x, 2026), by the author of tally-database-loader. Distributed as a zip / one-click `.mcpb` Claude Desktop extension — **not on npm**. Alternative: `taxor-ai/tally-mcp` (Go, early-stage, can create vouchers). Both talk to **TallyPrime's XML/HTTP gateway**: F1 → Settings → Connectivity → "TallyPrime acts as: Server", port **9000**. Licensed Tally only (not Educational) | **MCP** (real, community) | `.mcp.json` entry pointing `node` at the downloaded `dist/index.mjs`; see SETUP.md |
| **Excel** | `haris-musa/excel-mcp-server` — on PyPI, run `uvx excel-mcp-server stdio`, works without Excel installed (create/read/write, formulas, charts, pivots). Alternative: `@negokaz/excel-mcp-server` on npm | **MCP** (real, maintained) | `.mcp.json` entry; see SETUP.md |
| **Gmail** | Two honest options. (1) **First-party Claude connector** (claude.ai / Claude Desktop → Settings → Connectors → Gmail): read/search/**draft only — it cannot send**, which matches the desk's send gate perfectly. Not an `.mcp.json` entry. (2) Community MCP `GongRzhe/Gmail-MCP-Server` (`@gongrzhe/server-gmail-autoauth-mcp` on npm): **can send email** — a governance risk — needs a Google Cloud OAuth client, and has been unmaintained since Aug 2025 | Connector / **MCP** | Prefer the first-party connector. If you must use the community MCP, the send gate + tool-consent gate still apply |
| **Filesystem** | `@modelcontextprotocol/server-filesystem` (official) — scope Claude Desktop to the engagement folder | **MCP** (real, official) | `npx -y @modelcontextprotocol/server-filesystem <folder>` |
| **Indian Kanoon** | No production MCP (see case-law section) | script | `scripts/indiankanoon-lookup.sh` + `INDIANKANOON_API_TOKEN` in `.env` |

---

## What we could NOT verify (honesty ledger)

- **Zauba Corp** as a developer API (site exists; public API not found).
- **NJDG's open API** — reportedly restricted to government departments; no public developer portal found. Assume unusable by private firms.
- Direct page contents of `incometaxindia.gov.in`, `mca.gov.in`, `data.gov.in` (all 403 to automated fetchers) — URLs corroborated via official-domain search results and secondary sources, and they work in a browser.
- Interior endpoint details of GSTN's "Public API" section (portal verified; endpoint-level detail requires GSP onboarding).
- Aggregator-only Tally MCP listings (lobehub/glama entries other than the two named repos).

If a specialist ever needs a source not on this page, the answer is: **add it here first** (verify it exists, note its access model), then wire it in. The desk does not call sources this file doesn't list.
