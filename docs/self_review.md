# Gate 5 self-review (2026-11-27; H1 rows added the same day after the Trends exports; H1 robustness rows added 2026-12-03)

Every number in `outputs/findings.md`, `README.md` and the deck, traced to its source. "Re-checked" means `src/analysis.py` was re-run, or the number was recomputed by hand from the cited figures, on 2026-11-27.

## Number trace

| Number (as stated) | Tag | Source / derivation | Re-checked |
|---|---|---|---|
| Online share of retail 12.5% (2022), 14.3% (2025); +1.8 pts | data / calc | stat.gov.kz publication 488906, Table 1 (published 25 May 2026) → `data/clean/statkz_ecommerce.csv` | ✅ matches the publication text (validation report) |
| Marketplace average check KZT 19.6k → 18.4k, −6% | data / calc | PwC 6M2025 RU PDF p. 12 → `manual_figures.csv`; 18.4/19.6 − 1 = −6.1% | ✅ |
| Online-store average check KZT 32.1k → 37.7k, +17% | data / calc | PwC 6M2025 RU PDF p. 12; 37.7/32.1 − 1 = +17.4% | ✅ |
| Marketplaces 92% of e-commerce value | data | PwC 6M2025 RU PDF p. 12–13 | ✅ |
| Kaspi purchases +83%, GMV +16% | data | Kaspi 20-F FY2025 PDF p. 106 (purchases vs GMV) and p. 93 (GMV) | ✅ |
| Kaspi value per purchase ≈ −37% | calc | 1.16/1.83 − 1 = −36.6% (`implied_value_per_purchase_change`, unit-tested) | ✅ |
| "Purchases grew 5× faster" | calc | 83/16 = 5.2 | ✅ |
| Lower-tier origin share 75.9% → 60.9% (−15.1 pts), HS 3304 | calc | UN Comtrade → `derived_h2_tier_shares.csv` | ✅ |
| Lower-tier origin share 95.7% → 86.5% (−9.2 pts), HS 3305 | calc | same | ✅ |
| France 7.1% → 14.6%; Russia 39.8% → 29.4% (HS 3304) | calc | UN Comtrade partner shares, 2019–21 vs 2023–25 | ✅ |
| Makeup +29.7%/yr, hair +24.4%/yr, skin care +23.0%/yr (2021–25) | calc | UN Comtrade HS6, grouped (`HS6_GROUP` in `src/analysis.py`) | ✅ |
| Lip make-up +43.2%/yr (US$7.2m → 30.3m); eye make-up +34.5%/yr (US$12.4m → 40.5m) | calc | `derived_hs6_growth.csv` | ✅ |
| BusinesStat: 65 → 80 thousand t (+23%), hair care +33%, skin care +31% (2021–25, volume) | data | businesstat.ru news, 12 Mar 2026 (public summary) | ✅ quoted as published; method not reproducible |
| KZT per US$ 425.9 (2021) → 521.0 (2025) | data | World Bank `PA.NUS.FCRF` → `data/clean/worldbank.csv` | ✅ |
| H1 capture ratio change 2022→2025 (RU terms): Garnier −39.6%, NYX −54.6%, Maybelline +34.7% | calc | Google Trends manual exports (27 Nov 2026) → `src/trends.py` (unit-tested) → `data/clean/derived_h1_capture.csv` | ✅ re-run 27 Nov 2026 |
| Garnier R 1.73 → 1.05; NYX 0.22 → 0.10; Maybelline 0.15 → 0.20 | calc | same | ✅ |
| Category avg index: micellar water 20.8 → 37.8; lipstick 55.2 → 57.1; mascara 46.7 → 48.7; hair dye 67.4 → 62.9 | calc | same (calendar-year means of the weekly index) | ✅ |
| Zero-week shares: Garnier EN 98%, NYX EN 30.5%, L'Oréal Paris 99–100%, Maybelline EN 43% | calc | same; rule clarified before results (commit `5448c8b`) | ✅ |
| NYX EN-pair R change −67.4% (reported, not counted) | calc | same | ✅ |
| Robustness, Latin + Cyrillic brand R 2022→25: Garnier 3.91 → 1.80 (−54.0%); Maybelline 0.21 → 0.18 (−11.5%); L'Oréal Paris 0.44 → 0.69 (+57.1%, exploratory) | calc | Google Trends manual exports (3 Dec 2026) → `src/trends.py --robustness` (unit-tested) → `data/clean/derived_h1_robustness.csv` | ✅ re-run 3 Dec 2026 |
| Local-spelling share of brand searches: Garnier 58% → 41%; Maybelline 30% → 9%; L'Oréal Paris 99% → 99% | calc | same | ✅ |
| Re-export replication (Latin term only): Garnier −35.4% vs −39.6%; NYX −51.1% vs −54.6%; Maybelline +16.1% vs +34.7% (flagged, gap 18.7 pts > 10-pt tolerance) | calc | same | ✅ |
| Hair-dye category avg index in the robustness export: 67.2 → 61.7 | calc | same | ✅ |
| L'Oréal CPD sales €16,089.7m, 36.5%, +3.5% LFL, +0.7% reported, 21.4% margin | data | L'Oréal 2025 URD, art. 40 and 45 (in `data_sources.md` only) | ✅ |
| Group FX −3.6%, scope +0.9% | data | L'Oréal 2025 URD, art. 39 | ✅ |

**No `[estimate]` numbers are used** in the findings, README or deck.

## Unverified or skipped

1. **H1 (updated 27 Nov 2026):** tested on the author's manual exports; partially confirmed.
   - Cyrillic-spelling robustness check run on 3 Dec 2026 (rule committed before export, `33cba59`). Not covered: NYX («Никс» contaminated, author's exclusion) and a clean L'Oréal Paris signal (G13, G14). Related queries were recorded only for «Никс».
   - Trends exports are not reproducible to the decimal: Google re-samples them, so a fresh export can differ slightly.
2. **H2's optional CPI test was skipped:** the stat.gov.kz personal-care CPI series was not located (G11).
3. **No beauty category split** exists in the Kaspi 20-F or either PwC report (G5, G12). The beauty link in Finding 1 is an inference.
4. **Comtrade 2025 figures** are first-release and may be revised.
5. **The World Bank 2025 values** (GDP per capita, population, exchange rate) are the latest WDI release and were used only for context, not in any verdict.
6. **Deck.** Since 2026-12-03 the shipped deck is the author's hand-redesigned `outputs/deck/kz_beauty_growth_summary_v2.pptx`; the first generated draft (`src/deck.py`) is git-ignored. Its chart data was checked against the analysis: Exhibit 1 matches stat.gov.kz exactly; Exhibit 2 bars are rounded to whole percentages (75.9 → 76, 60.9 → 61, 95.7 → 96, 86.5 → 86); Exhibit 3 shows Garnier's Latin-only change from the 27 Nov export (−39.6%) next to the Latin + Cyrillic change from the 3 Dec export (−54.0%); the same-export Latin-only figure is −35.4%.
7. **The chart palette validator** (needs Node) could not run. The charts use the reference palette's documented, colour-vision-checked slots, and every value is labelled directly.

## Pre-publish audit (re-run 2026-12-03 before the first push, to a private repo)

- **Personal data:** tracked files and full history grepped for personal names and emails, local paths, target-company or role wording, CV or coaching wording, and secrets. Only matches: the approved GitHub handle in deck metadata, and the word "interviews" in G8 (consumer research). ✅
- **File metadata:** earlier generated decks: creator and last-modified-by = `Talgat20056`. **v2 deck (2026-12-03):** creator, last-modified-by and the slide-1 byline carry the author's real name, **kept by the author's decision**; title set to the neutral project title; subject and Company cleared (were PptxGenJS defaults). PNGs carry only DPI metadata, no author or software tags. ✅
- **Disclaimer in the v2 deck:** a static (non-placeholder) text shape in slide layouts 2 and 3, which all 7 slides use, so it appears on every slide. ✅
- **Git-ignored:** `.env`, `data/raw/`, `data/interim/`, `private/`, `*.pdf` and `.venv/` are all ignored; none are tracked. ✅
- **Commits:** all authored and committed by `Talgat20056 <63348753+Talgat20056@users.noreply.github.com>`. Commits up to `d8bf118` have no co-author trailers; from 3 Dec 2026 (`33cba59` on) they carry a `Co-Authored-By: Claude` trailer, kept by the author's decision (2026-12-03). ✅

## Pre-public audit (2026-12-18, before switching the repository to public)

- Full history (all branches and the merged pull request) re-scanned for secrets, `.env` files, tokens, emails, phone numbers, local paths and non-public company information. None found. ✅
- Deck v1 (in history) and v2: speaker notes empty, no comments; embedded chart workbooks hold chart data only. ✅
- Wording: process notes now refer to "the author"; leftover conversational phrasing removed from `data_sources.md`. ✅
- Added `LICENSE` (MIT, code only) and a licence note in `README.md`. ✅
