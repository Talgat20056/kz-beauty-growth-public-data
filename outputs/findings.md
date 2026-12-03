# Findings: where can mass-market beauty grow in Kazakhstan in 2027–2028?

*Independent student analysis using public data only, as of 27 Nov 2026; H1 robustness check added 3 Dec 2026. Not affiliated with, commissioned or endorsed by L'Oréal, Kaspi.kz, PwC, BusinesStat or any retailer. Not investment advice.*

Tags: `[data]` = taken directly from a source · `[calc]` = derived by code (`src/analysis.py`) · `[estimate]` = depends on assumptions (none used in these findings).

## The answer

For L'Oréal's Consumer Products brands (L'Oréal Paris, Maybelline New York, Garnier, NYX Professional Makeup), public data supports three moves in Kazakhstan:

1. **Channel: win on marketplaces with replenishment purchases.** Online's share of retail is rising, and online baskets are getting smaller and more frequent. (H3, confirmed)
2. **Price: don't lead with price cuts.** There is no evidence that Kazakhstan's beauty demand is trading down. The import mix moved *away* from low-price origins. (H2, killed)
3. **Brand × category: re-energise Garnier in micellar water; NYX in lipstick is a weaker second candidate.** Both brands lost search share against categories that held or grew. Garnier's loss survives when its Cyrillic spellings are counted too. NYX's could not be checked that way. Makeup is also the fastest-growing beauty import. (H1, partially confirmed)

**What remains open:** L'Oréal Paris could not be tested under H1's rules (only an exploratory signal exists), and NYX's result could not be checked against Cyrillic spellings (`docs/data_gaps.md` G13–G14).

---

## Finding 1: online is becoming an everyday, small-basket channel (H3: confirmed)

**Number**
- Online's share of Kazakhstan retail rose from **12.5% in 2022 to 14.3% in 2025** (+1.8 pts) `[data]`.
  - Source: stat.gov.kz, *E-commerce in the Republic of Kazakhstan (2025)*, published 25 May 2026, https://stat.gov.kz/en/industries/economy/local-market/publications/488906/.
- At the same time, the average marketplace check fell **6%**, from KZT 19.6k to 18.4k (H1 2024 → H1 2025) `[data]`.
  - Online-store checks rose 17%, from KZT 32.1k to 37.7k `[data]`.
  - Marketplaces hold **92%** of e-commerce value `[data]`.
  - Source: PwC Kazakhstan / Strategy&, *Retail e-commerce market, 6M2025*, RU PDF p. 11–13, https://www.pwc.com/kz/en/publications/e-commerce-analysis/e-commerce-6m2025.html.
- On Kaspi.kz in 2025, purchases grew **+83%** while sales value (GMV) grew **+16%** `[data]`. That implies value per purchase fell about **37%** `[calc]` (1.16 / 1.83 − 1).
  - Source: Kaspi.kz Form 20-F FY2025, PDF p. 93 and 106, https://ir.kaspi.kz/media/Form_20-F_2025.pdf.

**So what.** Growth online comes from **more purchases at lower value**, not bigger baskets. That is the pattern of replenishment goods: shampoo, micellar water, mascara.

*Inference, not tested:* no public source splits Kazakhstan e-commerce by category, so we cannot show that beauty itself follows this pattern.

**Recommended action** (to validate with marketplace category data):
- Make CPD's replenishment products easy to re-buy on marketplaces: always in stock, entry-price pack sizes, multipacks.
- Measure success by purchase frequency and repeat rate, not basket size.

![Online share](charts/h3_ecom_share.png)
![Average check](charts/h3_average_check.png)
![Kaspi purchases vs GMV](charts/h3_kaspi_purchases_vs_gmv.png)

---

## Finding 2: no sign that consumers are trading down (H2: killed)

**Number.** We split the countries Kazakhstan imports beauty from by price per kg (2019–21). Origins below the median price per kg ("lower-tier") **lost** import share between 2019–21 and 2023–25 `[calc]`:

| Product group | Lower-tier share, 2019–21 | 2023–25 | Change |
|---|---|---|---|
| **HS 3304** beauty, make-up and skin care | 75.9% | 60.9% | **−15.1 pts** |
| **HS 3305** hair preparations | 95.7% | 86.5% | **−9.2 pts** |

- Within HS 3304, France's share rose from 7.1% to 14.6%, and Russia's fell from 39.8% to 29.4% `[calc]`.
- Source: UN Comtrade public API, reporter Kazakhstan, imports (CIF US$), retrieved 27 Nov 2026. Shares are in `data/clean/derived_h2_tier_shares.csv`.
- The verdict holds under all three alternative definitions: a minimum size filter, a value-weighted cut-off, and excluding Russia (`derived_h2_sensitivity.csv`).

**So what**
- The pre-registered "mass price points" part of the Day-1 answer is **killed**. Nothing in public data says Kazakhstan's beauty demand is moving down-market.
- This does **not** prove consumers are trading up. Post-2022 supply-chain rerouting (e.g. supply moving from Russian to EU origins) could produce the same import pattern (`docs/limitations.md`).

**Recommended action**
- Avoid broad price cuts or down-tiering of the range as a growth lever.
- Protect current price positioning, and test premium-leaning innovation (e.g. serums, colour cosmetics).
- Use smaller pack sizes rather than lower prices per ml where an entry price is needed online (Finding 1). This is a hypothesis for a controlled test, not a finding.

![Lower-tier share](charts/h2_lower_tier_share.png)
![Origin shifts](charts/h2_origin_share_change.png)

---

## Finding 3: Garnier is losing search ground in micellar water, and NYX probably in lipstick (H1: partially confirmed)

**Number.** The capture ratio R is the brand's search interest divided by its category's, both from the same Google Trends request. Changes from 2022 to 2025, Kazakhstan, Russian category terms `[calc]`:

| Brand vs core category | R 2022 → 2025 | Category interest (avg index) 2022 → 2025 | Brand verdict |
|---|---|---|---|
| **Garnier** vs мицеллярная вода (micellar water) | 1.73 → 1.05 (**−39.6%**) | 20.8 → 37.8 (rising) | Partial |
| **NYX** vs помада (lipstick) | 0.22 → 0.10 (**−54.6%**) | 55.2 → 57.1 (flat or up) | Partial |
| **Maybelline** vs тушь (mascara) | 0.15 → 0.20 (**+34.7%**) | 46.7 → 48.7 | Killed |
| **L'Oréal Paris** vs краска для волос (hair dye) | — | 67.4 → 62.9 | Not testable (brand 0 in 208 of 210 weeks) |

- Data source: Google Trends (https://www.google.com/trends), Kazakhstan, weekly, 2022–2025, exported 27 Nov 2026 (`data/clean/derived_h1_capture.csv`).
- Garnier and NYX meet the pre-registered −20% "confirm" threshold on the Russian terms, but are capped at **partial**: their English-term pairs failed the zero-week rule (Garnier 98% zero weeks; NYX 30.5%, just over the 30% limit). NYX's English pair also fell (−67.4%), but it is not counted.
- *Category context:* makeup imports grew **29.7% a year** in 2021–25, vs hair care **24.4%** and skin care **23.0%**. Lip make-up grew **43.2%** a year (US$7.2m → 30.3m) and eye make-up **34.5%** (US$12.4m → 40.5m) `[calc]` (UN Comtrade HS6, retrieved 27 Nov 2026).
- *Cross-check:* BusinesStat's public summary reports cosmetics volume +23% (65 → 80 thousand tonnes) in 2021–2025, hair care +33% and skin care +31% `[data]` (https://businesstat.ru/news/cosmetic_kazakhstan1/, 12 Mar 2026).

**Robustness check: Cyrillic brand spellings** (rule set before the export, commit `33cba59`; it can weaken or withdraw a result, never upgrade one). Each request had three terms: H1's Latin brand name, the local spellings joined into one term, and H1's Russian category term `[calc]`:

| Brand | Local spellings added | R, Latin + local, 2022 → 2025 | Local share of brand searches 2022 → 2025 | Outcome |
|---|---|---|---|---|
| **Garnier** | Гарньер + Гарнье | 3.91 → 1.80 (**−54.0%**) | 58% → 41% | **Holds** |
| **NYX** | Никс | — | — | **Not testable**: «Никс» searches are about a Twitch streamer and the New York Knicks, not the brand |
| **Maybelline** | Мейбеллин + Мейбелин + Мэйбеллин | 0.21 → 0.18 (**−11.5%**) | 30% → 9% | **Conflicts** with the kill (narrowly); verdict unchanged |
| **L'Oréal Paris** | Лореаль + Лореаль Париж + Loreal | 0.44 → 0.69 (**+57.1%**); category 67.2 → 61.7 | 99% → 99% | **Exploratory only** |

- Data source: Google Trends (https://www.google.com/trends), Kazakhstan, weekly, 2022–2025, exported 3 Dec 2026 (`data/clean/derived_h1_robustness.csv`).
- **Garnier is not a spelling artefact.** Searches did not move to Cyrillic; the Cyrillic share fell. The re-export reproduces H1 (Latin term alone −35.4% vs −39.6%).
- **NYX stays unverified on this point.** The Latin re-export reproduces H1 (−51.1% vs −54.6%), but a shift to a Cyrillic spelling cannot be ruled out.
- **Maybelline's gain is not robust.** The Latin term alone gave +16.1% in the re-export vs +34.7% in H1. That gap of 18.7 pts is above the 10-pt replication tolerance, so it is flagged as Trends sampling noise. Adding the Cyrillic spellings, whose searches fell, tips the ratio to −11.5%.
- **L'Oréal Paris** is searched almost entirely as «Лореаль» / "Loreal", not "L'Oreal Paris", and that combined term gained on a shrinking hair-dye category. These terms also pick up group-level searches, and the rule was set after H1, so this cannot change H1's verdict.

**So what**
- Interest in micellar water and lipstick in Kazakhstan held up or grew, but a shrinking share of it goes to Garnier and NYX by name. For Garnier this holds across spellings: demand exists that the brand is not capturing in search.
- Maybelline in mascara is roughly flat once spellings and sampling noise are allowed for: neither losing clearly nor a clear benchmark.
- *Caveats:* search interest is not sales. Brand searches cover the whole brand. Related queries were checked only for «Никс» (`docs/limitations.md`).

**Recommended action**
- Prioritise search and marketplace visibility for **Garnier micellar water**: content, ratings, sponsored placement on marketplaces (links to Finding 1).
- Treat **NYX lip products** as a second candidate. Validate it with marketplace data before committing budget, because its spelling check was not possible.
- Do not use Maybelline mascara as a benchmark. Its result moved between two exports of the same terms.

![Capture ratio](charts/h1_capture_ratio.png)
![Category growth](charts/h1_context_category_growth.png)

---

## Hypothesis scorecard

| Hypothesis | Verdict | Key number |
|---|---|---|
| H1 Brand × category capture | **Partially confirmed** | R: Garnier −39.6%, NYX −54.6% (partial; one spelling usable); Maybelline +34.7% (killed); L'Oréal Paris not testable `[calc]`. Cyrillic check: Garnier holds (−54.0%); NYX not testable; Maybelline conflicts (−11.5%) |
| H2 Demand shifting to lower price tiers | **Killed** | Lower-tier origin share −15.1 pts (3304), −9.2 pts (3305) `[calc]` |
| H3 Online growth driven by frequent, low-ticket purchases | **Confirmed** | Online share +1.8 pts `[data]`; average check −6% (PwC) `[data]`, ≈ −37% per purchase (Kaspi) `[calc]` |
