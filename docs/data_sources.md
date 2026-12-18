# Data source register

Last checked: 2026-11-27. No data has been collected yet.
Tags: `[data]` = taken directly from a source · `[calc]` = derived by code from `[data]` · `[estimate]` = depends on assumptions.

## Status

| # | Source | Status | Use |
|---|--------|--------|-----|
| 1 | L'Oréal 2025 Universal Registration Document (URD) | ✅ approved | Cite individual figures with page links. Do not copy tables or commit the PDF |
| 2 | Google Trends (manual CSV export) | ✅ approved | Downloaded by hand; cite "Data source: Google Trends (https://www.google.com/trends)" |
| 3 | Kaspi.kz product pages | ❌ dropped (author's decision, 2026-11-27) | No product-level data, neither scraped nor hand-collected. See `data_gaps.md` |
| 4 | stat.gov.kz (Bureau of National Statistics) | ✅ approved | Download the official .xlsx files and cite the source |
| 5 | Wildberries.kz | ❌ excluded | Site blocks automated access (bot challenge) |
| 6 | World Bank World Development Indicators | ✅ approved | Macro context. Re-check the CC BY 4.0 licence when the data is downloaded |
| 7 | UN Comtrade: HS 3304 / 3305 imports into Kazakhstan | ✅ approved | Publish derived figures only. The raw extract stays in git-ignored `data/raw/` |
| 8 | data.egov.kz | ⏸ on hold | Waiting for a dataset licence |
| 9a | Kaspi.kz Form 20-F FY2025 | ✅ approved (2026-11-27) | Market-level e-commerce figures only. It contains **no** category or beauty figures |
| 9b | PwC Kazakhstan e-commerce reports | ✅ approved (2026-11-27): public pages, plus the two PDFs once downloaded by hand | Headline figures are on the public web pages. The PDFs (where any category split would be) can't be fetched automatically, see below |
| 9c | Mastercard Kazakhstan e-commerce study | ❌ excluded (2026-11-27) | Site terms grant personal use only and prohibit republishing and derivative works |
| 9d | BusinesStat (public summaries only) | ✅ approved (2026-11-27): public figures only | Two public news figures, usable only as a labelled cross-check |
| 9e | Kursiv / Gold Apple "top makeup" mention | ❌ excluded from analysis (2026-11-27) | The original source is a single retailer's unpublished analytics, with no stated metric |

---

## 1. L'Oréal 2025 Universal Registration Document

- **Terms** (https://loreal-finance.com/eng/terms-use): reproducing or distributing the site is prohibited, and downloadable content is licensed for personal, non-commercial use. We cite individual figures with their page link and copy nothing wholesale.
- **Figures confirmed (FY2025, as of 31 Dec 2025):**
  - Consumer Products sales: €16,089.7m, 36.5% of group, +3.5% like-for-like, +0.7% reported `[data]` ([art. 40](https://www.loreal-finance.com/eng/2025-universal-registration-document/en/article/40/))
  - Consumer Products operating margin: 21.4% (+30 bp) `[data]` ([art. 45](https://www.loreal-finance.com/eng/2025-universal-registration-document/en/article/45/))
  - Group sales by category, all Divisions combined: haircare +12.9% like-for-like, makeup +3.5%, skincare +0.4% `[data]` (art. 45)
  - **Group growth bridge:** +4.0% like-for-like; +0.9% from scope changes; +4.9% at constant exchange rates; −3.6% from currency; +1.3% reported `[data]` ([art. 39](https://www.loreal-finance.com/eng/2025-universal-registration-document/en/article/39/))
  - **Consumer Products growth bridge:** not disclosed on these pages. The 2.8-point gap between like-for-like and reported growth is `[calc]` (3.5 − 0.7). The URD gives the currency and scope split only at group level.
  - The Dr.G acquisition (art. 40: "recently acquired") adds positive scope, so CPD's currency drag was probably **larger** than 2.8 pts. This is an inference, not a disclosed figure.
- **Not available:** Kazakhstan sales, brand sales, Consumer Products by category, and which zone Kazakhstan reports in. → `data_gaps.md`

## 2. Google Trends

- Manual CSV export is supported, and reuse is allowed with attribution ([help article](https://support.google.com/trends/answer/4365538)).
- pytrends is archived and unofficial, and robots.txt disallows `/explore?`, so it is not used.
- Values are a relative index from 0 to 100, normalised within one request. Values can only be compared when they come from the same request.

## 3. Kaspi.kz product pages: dropped

robots.txt allows product pages, but no visitor terms cover the shop. The author decided (2026-11-27) not to collect any Kaspi product-level data. Brand-level sales on Kaspi are not public, so the analysis uses category- and market-level proxies (see `hypothesis_tree.md`).

## 4. stat.gov.kz

- **Reuse:** free, for any purpose, with a reference to the source (https://stat.gov.kz/en/description/).
- **Share of e-commerce in retail trade:** 3.6% (2021), 12.5% (2022), 12.7% (2023), 14.1% (2024), 14.3% (2025), marketplaces included from 2022 `[data]`.
  - Source: [publication 488906](https://stat.gov.kz/en/industries/economy/local-market/publications/488906/), published 25 May 2026.
  - ⚠️ The 2021 figure excludes marketplaces, so the 2021→2022 jump is partly a change of method.
- **Still to confirm at Gate 2:** a working link for population by region; the consumer price index for personal-care and cosmetic goods (a candidate for H2).

## 6–7. World Bank, UN Comtrade

- Both approved.
- Comtrade licence: free for internal use; re-dissemination of raw data is restricted. We publish only derived aggregates (CAGR, shares, unit values).
- **Check at Gate 2:** whether Kazakhstan has reported 2025 data, and whether subheading detail exists, e.g. 330499 (skin care, approx.) and 330510 (shampoo).

## 9a. Kaspi.kz Form 20-F FY2025: verified

- **Primary filing:** https://ir.kaspi.kz/media/Form_20-F_2025.pdf, filed with the SEC on 16 Mar 2026. Also on EDGAR, CIK 1985487.
- **Category figures:** none. The full text has no "beauty", "cosmetics" or "health & beauty" breakdown. The only e-commerce split is general goods 66%, e-Cars 27%, e-Grocery 7% of e-Commerce GMV `[data]` (PDF p. 93).
- **Usable market-level figures:**
  - e-Commerce GMV: ₸3,183bn in 2025, +16% from ₸2,755bn `[data]` (PDF p. 93)
  - Marketplace Active Consumers: 8.8m, +9% `[data]` (PDF p. 93)
  - e-Commerce Purchases grew 83% vs e-Commerce GMV +16% `[data]` (PDF p. 106)
  - → implied value per purchase 1.16 / 1.83 − 1 ≈ **−37%** `[calc]`. Caveat: this purchase count includes e-Grocery and e-Cars, and the mix changed.
- **Definitions** (PDF p. 5): e-Commerce GMV is the total value of goods and services sold in the e-Commerce business of Marketplace.

## 9b. PwC Kazakhstan: partly verified

- **Status of the PDFs:** the HTML pages were read in a browser. The PDFs return HTTP 403 to automated download, and opening one in the browser triggers a file download.
  - **To finish verification:** save the two PDFs by hand into `private/inbox/` (git-ignored). The open question is whether they contain a category split. The 12M2024 page's listed contents do **not** mention categories.
- **Latest edition:** "Analysis for 6 months of 2025" is the newest on the [index page](https://www.pwc.com/kz/en/publications/e-commerce-analysis.html). No 12M2025 edition yet.
- **6M2025** ([page](https://www.pwc.com/kz/en/publications/e-commerce-analysis/e-commerce-6m2025.html)):
  - Market: ₸1.7tn (+19% YoY), USD 3.4bn (+4%) `[data]`
  - E-commerce share of retail: 17.1% `[data]`
  - Transactions: +27% YoY `[data]`
  - Average order value: −6% YoY in tenge `[data]`
  - Marketplaces: 92% of sales value and 96% of transactions `[data]`
  - Marketplace average order value −6% vs online stores +17% `[data]`
  - Method: respondent data from Kaspi.kz, Halyk Market and confidential others, plus second-tier banks.
- **12M2024** ([page](https://www.pwc.com/kz/en/publications/e-commerce-analysis/e-commerce-12m2024.html)): with the Digital Kazakhstan Association. Listed contents: volume, share of retail, transactions and average check, marketplace share, trends. No category split listed.
- **Terms:** the footer reads "© 2018–2026 PwC. All rights reserved"; no reuse licence was found. → Cite headline figures with attribution and do not reproduce charts.
- ⚠️ **PwC's 17.1% ≠ stat.gov.kz's 14.3%.** The two use different methods and periods. We never mix them in one series.

## 9c. Mastercard Kazakhstan e-commerce study: recommend not using

- **PDF:** https://www.mastercard.com/content/dam/mccom/eeu/kazakhstan/documents/20260909_KZ_eCom_CAFS_Short.pdf. Returns HTTP 403 to automated fetch, so its content was not reviewed for this analysis.
- **Terms** ([Terms of Use](https://www.mastercard.com/us/en/terms-of-use.html)):
  - a licence to view, share, print or download content "for your own personal use";
  - no right to "republish, distribute, copy … prepare derivative works";
  - "You may not use automated systems … to access the Site."
- The PDF is also marked "Proprietary and Confidential". Together, these rule it out as an analysis input.
- At most, `limitations.md` can say that other published estimates of the market differ, citing a news report (e.g. [Kursiv, 14 Sep 2026](https://kz.kursiv.media/en/2026-09-14/engk-yeri-temu-purchases-in-kazakhstan-skyrocket-189-fold-in-two-years/)) and not the PDF. It is never used in a calculation.

## 9d. BusinesStat: public summaries only

- **Full report:** paid, at RUB 138,600 for the 2021–2025 edition dated 24 Mar 2026 ([RBC listing](https://marketing.rbc.ru/research/49477/)).
  - Its offer ([oferta](https://businesstat.ru/oferta)) bars purchasers from publishing reports online (cl. 7.5) but allows quoting (cl. 7.6).
- **Public figures** ([BusinesStat news, 12 Mar 2026](https://businesstat.ru/news/cosmetic_kazakhstan1/)):
  - Kazakhstan cosmetics sales: +23%, 65 → 80 thousand tonnes, 2021–2025 `[data]`
  - Hair care +33%, skin care +31%, oral care +29% (volume, 2021–2025) `[data]`
  - The only annual decline was in 2024 `[data]`
  - Imports dominate, mainly from Russia and China (qualitative)
- **Method** (as listed): national statistics, National Bank, IMF, expert estimates, trade data. Not reproducible by us.
- **Use:** a labelled cross-check for category growth (H1 and H2), never a primary input. Volumes are in **tonnes**, not value.

## 9e. Kursiv / Gold Apple "top makeup" mention: anecdotal only

- **Articles:** [12 Nov 2025](https://kz.kursiv.media/2025-11-12/fvfv-kazahstancy-tratyat-na-kosmetiku-i-parfyumeriyu-v-razy-menshe-chem-rossiyane-i-araby/) and [12 Sep 2025](https://kz.kursiv.media/2025-09-12/fvfv-kakie-tovary-kazahstancy-chasche-vsego-pokupayut-v-zolotom-yabloke/), same author.
- **Source:** both attribute the data to Gold Apple (Золотое Яблоко) analysts, supplied on request. There is no press release, report or methodology.
- **The claim itself:** the Telescopic "leader" mention has no metric (units or value), no rank and no sample.
- **Verdict:** it cannot be verified, and it covers one retailer's own shoppers only. → It goes into `limitations.md` as an anecdote if at all, and never into a chart or calculation.
- The same articles' other figures (e.g. 73% of Gold Apple's KZ sales offline) share this weakness.
