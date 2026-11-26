# Data gaps

What public data cannot tell us, why, and what it would take to close each gap. Last updated: 2026-11-27.

| # | Gap | Why it matters | Why we don't have it | What would close it |
|---|-----|----------------|----------------------|---------------------|
| G1 | **L'Oréal sales in Kazakhstan** (total, by Division, by brand) | It is the direct measure of the governing question | The URD reports by Division and by Region only. Kazakhstan's reporting zone is not stated | Company disclosure, or Kazakhstan statutory accounts of the local subsidiary if filed publicly (not yet checked) |
| G2 | **Brand-level sales and market shares on Kaspi.kz** | Shows which brand wins the online shelf | Kaspi does not publish brand or category sales. **Owner decision (2026-11-27): no Kaspi product-level data is collected, neither scraped nor hand-sampled.** | Kaspi seller analytics (paid or merchant-only), or a retail panel (NielsenIQ, Kantar, Euromonitor; paid) |
| G3 | **SKU prices, pack sizes, price per 100 ml** | Needed for the original H2 (pack-price architecture) | Depends on G2 | Store-audit data, or a documented price-collection study with the retailer's permission |
| G4 | **Review counts and review velocity by SKU** | Needed for the original H3 (assortment / content gaps) | Depends on G2 | Same as G2 |
| G5 | **Beauty's share of e-commerce in Kazakhstan** | Links channel trends to CPD's categories | The Kaspi 20-F gives no category split. PwC's public pages show none; the PDFs are still to be checked | PwC PDFs (manual download pending), or a statistical breakdown by product group from stat.gov.kz (not yet found) |
| G6 | **Beauty market size in value (KZT)** | Gives the size of the prize | BusinesStat's full report is paid; public figures are in tonnes only | Paid report, or a `[estimate]` built from imports (UN Comtrade) plus local production (stat.gov.kz), with stated assumptions |
| G7 | **Retail price tiers** (mass / masstige / premium) by category | Needed to answer "by price tier" | No public retail-price panel | Import unit values (H2) are a partial proxy only; see `hypothesis_tree.md` |
| G8 | **Consumer research** (usage, attitudes, switching) | Explains *why* demand moves | No public survey for Kazakhstan beauty was found | A primary survey (out of scope; we do not invent quotes or interviews) |
| G9 | **Gold Apple "top products"** (Kursiv) | Only public product-level signal in Kazakhstan | The source is one retailer's unpublished analytics, with no metric | The retailer publishing its method; until then it is anecdotal only |
| G10 | **Google Trends exports for H1** (added at Gate 2, 2026-11-27) | H1's capture-ratio test depends entirely on them | The approved method is a manual export by the project owner; automated access is ruled out (robots.txt disallows `/explore?`, Google ToS). Gate 2 ran overnight without the owner, so no exports exist. **H1 = not testable with available data** in this run | Follow `docs/trends_export_protocol.md` (about 30 minutes of manual exports), then re-run `src/analysis.py` |
| G11 | **stat.gov.kz CPI for personal-care goods; population by region** (Gate 2) | Optional second test for H2; regional context | No working file link was verified in this run | Find the series in stat.gov.kz's price-statistics section and add it to `src/acquire.py` |
| G12 | **Beauty split in PwC reports** (Gate 2) | Would make H3's beauty link testable | Both PDFs (12M2024, 6M2025) were read in full: **no category split** exists | None from PwC; see G5 |
