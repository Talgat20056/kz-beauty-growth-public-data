# Findings: where can mass-market beauty grow in Kazakhstan in 2027–2028?

*Independent student analysis using public data only, as of 27 Nov 2026. Not affiliated with, commissioned or endorsed by L'Oréal, Kaspi.kz, PwC, BusinesStat or any retailer. Not investment advice.*

Tags: `[data]` = taken directly from a source · `[calc]` = derived by code (`src/analysis.py`) · `[estimate]` = depends on assumptions (none used in these findings).

## The answer

For L'Oréal's Consumer Products brands (L'Oréal Paris, Maybelline New York, Garnier, NYX Professional Makeup), public data supports three moves in Kazakhstan:

1. **Channel: win on marketplaces with replenishment purchases.** Online's share of retail is rising, and online baskets are getting smaller and more frequent. (H3, confirmed)
2. **Price: don't lead with price cuts.** There is no evidence that Kazakhstan's beauty demand is trading down. The import mix moved *away* from low-price origins. (H2, killed)
3. **Category: look hardest at makeup.** Lip and eye make-up were the fastest-growing beauty imports in 2021–25. This is context only; the brand-level test (H1) is still open.

**What remains open:** which brand to back. H1 needs Google Trends exports that have not been collected yet (see `docs/trends_export_protocol.md`).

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

## Finding 3: makeup imports grew fastest (context; H1 not testable yet)

**Number**
- Kazakhstan's makeup imports grew **29.7% a year** in 2021–25, vs hair care **24.4%** and skin care **23.0%** `[calc]` (US$, CIF).
- Lip make-up grew **43.2% a year** (US$7.2m → 30.3m) and eye make-up **34.5%** (US$12.4m → 40.5m) `[calc]`.
- Source: UN Comtrade, HS 6-digit subheadings, retrieved 27 Nov 2026 (`data/clean/derived_hs6_growth.csv`).
- *Cross-check:* BusinesStat's public summary reports cosmetics sales volume up 23% in 2021–2025 (65 → 80 thousand tonnes), hair care +33% and skin care +31% (volume) `[data]` (https://businesstat.ru/news/cosmetic_kazakhstan1/, 12 Mar 2026). It gives no public makeup figure.

**So what**
- Makeup is where import value is growing fastest. In the CPD portfolio that is Maybelline New York's and NYX Professional Makeup's home ground, plus L'Oréal Paris makeup.
- *Caveats:* imports are not retail sales, US$ values include inflation and freight, and hair colour cannot be separated from other hair products. **H1, which would show whether a brand is under-capturing its category, is not testable yet.**

**Recommended action**
- Run the Google Trends exports (about 30 minutes; protocol in `docs/trends_export_protocol.md`) to test H1 for Maybelline (mascara), NYX (lipstick), Garnier (micellar water) and L'Oréal Paris (hair dye) before committing brand investment.

![Category growth](charts/h1_context_category_growth.png)

---

## Hypothesis scorecard

| Hypothesis | Verdict | Key number |
|---|---|---|
| H1 Brand × category capture | **Not testable with available data** | No Trends exports (gap G10) |
| H2 Demand shifting to lower price tiers | **Killed** | Lower-tier origin share −15.1 pts (3304), −9.2 pts (3305) `[calc]` |
| H3 Online growth driven by frequent, low-ticket purchases | **Confirmed** | Online share +1.8 pts `[data]`; average check −6% (PwC) `[data]`, ≈ −37% per purchase (Kaspi) `[calc]` |
