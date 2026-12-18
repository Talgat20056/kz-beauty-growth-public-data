# Mass-market beauty growth in Kazakhstan, 2027–2028: a public-data analysis

> **Disclaimer.** Independent student project built on public data only. Not affiliated with, commissioned or endorsed by L'Oréal, Kaspi.kz, PwC, BusinesStat or any retailer. Not investment advice. Built with AI-assisted coding (Claude Code); the analysis design and conclusions were reviewed by the author. No company logos or advertising images are used.

## Governing question

Where should L'Oréal's Consumer Products Division focus growth in Kazakhstan in 2027–2028 across its four global brands (L'Oréal Paris, Maybelline New York, Garnier, NYX Professional Makeup), by brand, category, channel and price tier?

## Answer (as of 27 Nov 2026)

| | Finding | Verdict |
|--|--|--|
| **Channel** | Online's share of retail rose from 12.5% (2022) to 14.3% (2025). Marketplace baskets shrank 6%, and on Kaspi purchases grew 5× faster than sales value. → Win marketplaces with replenishment purchases. | H3 **confirmed** |
| **Price tier** | Low-price import origins *lost* 15.1 pts (beauty and skin care) and 9.2 pts (hair) of import share. → No evidence of trading down; avoid price cuts as the growth lever. | H2 **killed** |
| **Brand × category** | Brand ÷ category search interest, 2022→25: Garnier vs micellar water −39.6% (−54.0% with Cyrillic spellings added), NYX vs lipstick −54.6% (Cyrillic check not possible), Maybelline vs mascara +34.7% (not robust); L'Oréal Paris untestable. Makeup imports grew fastest (29.7% a year). → Re-energise Garnier micellar; validate NYX lip before committing budget. | H1 **partially confirmed** |

Full write-up: [`outputs/findings.md`](outputs/findings.md) · Deck: [`outputs/deck/`](outputs/deck/) · Charts: [`outputs/charts/`](outputs/charts/)

## How it works

```mermaid
flowchart TD
    subgraph SRC["Public data"]
        WB["World Bank WDI"]
        CT["UN Comtrade<br/>HS 3304 / 3305"]
        SK["stat.gov.kz"]
        MF["Hand-entered figures<br/>Kaspi 20-F · PwC · L'Oréal URD"]
        GT["Google Trends<br/>manual exports"]
    end

    subgraph PIPE["Data pipeline"]
        ACQ["acquire.py<br/>download"]
        CLN["clean.py<br/>tidy tables"]
        VAL["validate.py<br/>Gate 2 checks"]
        CLEAN[("data/clean/")]
    end

    subgraph HYP["Hypothesis tests"]
        AN["analysis.py<br/>H1 · H2 · H3 + sensitivity"]
        TR["trends.py<br/>H1 capture ratios"]
        RES[("analysis_results.json")]
    end

    subgraph OUT["Outputs"]
        CH["charts.py<br/>action-titled charts"]
        FIND["findings.md"]
        DECK["summary deck<br/>(v2, hand-redesigned)"]
    end

    WB & CT & SK --> ACQ --> CLN --> CLEAN
    MF --> CLEAN
    CLEAN --> VAL
    GT --> TR --> AN
    CLEAN --> AN --> RES
    RES --> CH & FIND
    CH & FIND --> DECK
```

```
docs/hypothesis_tree.md   hypotheses + confirm/kill thresholds, set BEFORE the data was pulled
docs/data_sources.md      every source, its licence/terms check, and what it can and can't show
docs/data_gaps.md         what public data cannot tell us, and what would close each gap
docs/limitations.md       caveats behind each finding
docs/validation_report.md Gate 2 data checks (row counts, missing values, totals)
src/acquire.py            downloads public data into data/raw/ (git-ignored)
src/clean.py              tidy long tables -> data/clean/ (committed) and data/interim/ (git-ignored)
src/validate.py           sanity checks -> docs/validation_report.md
src/trends.py             H1 capture ratios from Google Trends exports
src/analysis.py           hypothesis tests + sensitivity analysis -> outputs/analysis_results.json
src/charts.py             charts with action titles and source footnotes
src/deck.py               builds the first generated draft deck (git-ignored); the shipped deck,
                          outputs/deck/kz_beauty_growth_summary_v2.pptx, was redesigned by hand
tests/                    unit tests for the cleaning and calculation functions
```

Reproduce:

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m src.acquire && .venv/bin/python -m src.clean && .venv/bin/python -m src.validate
.venv/bin/python -m src.analysis && .venv/bin/python -m src.charts
.venv/bin/python -m pytest -q
```

Every number is tagged **`[data]`** (taken directly from a source), **`[calc]`** (derived by code) or **`[estimate]`** (depends on stated assumptions).

## Data sources, licences and attribution

| Source | Used for | Licence / terms | In this repo |
|---|---|---|---|
| UN Comtrade public API: Kazakhstan imports, HS 3304/3305 | H2, category context | UN Comtrade terms: free use; re-dissemination of raw data restricted | **Derived aggregates only** (`data/clean/derived_*.csv`); raw extract git-ignored |
| Bureau of National Statistics, stat.gov.kz | H3 | Free reuse with a reference to the source (stat.gov.kz/en/description) | Cleaned table |
| World Bank World Development Indicators | Macro context | CC BY 4.0. "Source: World Bank, World Development Indicators" | Cleaned table |
| Kaspi.kz Form 20-F FY2025 (public SEC filing) | H3 | Public filing; figures cited with page numbers | Hand-entered figures |
| PwC Kazakhstan / Strategy&, e-commerce reports 12M2024 and 6M2025 | H3 | © PwC; headline figures cited with attribution; no charts reproduced | Hand-entered figures; PDFs not committed |
| L'Oréal 2025 Universal Registration Document | Company context | loreal-finance.com terms: no reproduction of the site; individual figures cited with links | Hand-entered figures |
| BusinesStat (public news summary only) | Cross-check | Paid report not used; public figures quoted with source | Hand-entered figures |
| Google Trends (manual exports, 27 Nov and 3 Dec 2026) | H1 and its robustness check | Manual CSV export from the web UI; "Data source: Google Trends (https://www.google.com/trends)" | Derived ratios (`data/clean/derived_h1_capture.csv`, `derived_h1_robustness.csv`); raw exports git-ignored |

Excluded sources and the reasons are in `docs/data_sources.md`: Kaspi product pages (author's decision), Mastercard study (personal-use terms), Wildberries (bot protection), retailer anecdotes (no method).

## Licence

Code (`src/`, `tests/`): MIT, see [`LICENSE`](LICENSE). Data and figures remain under each source's own terms listed above; the derived tables, charts, write-up and deck are shared for reference with attribution to those sources.
