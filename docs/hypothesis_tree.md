# Hypothesis tree (Gate 1: approved 2026-11-27)

Drafted and approved 2026-11-27. Thresholds are fixed **before** any data is pulled, so the data can kill a hypothesis.

## Governing question

Where should L'Oréal's Consumer Products Division (L'Oréal Paris, Maybelline New York, Garnier, NYX Professional Makeup) focus growth in Kazakhstan in 2027–2028, by brand, category, channel and price tier?

## Day-1 answer (to be tested, not assumed)

> Growth will come mainly from **haircare and skincare at mass price points**, sold through **marketplaces** as frequent, low-ticket replenishment purchases. Brand focus should go where a brand's search interest is **lagging its own category's growth**.

## Structure (MECE)

The three hypotheses cover three separate dimensions: what is bought (brand × category), at what price (tier) and where (channel). Each is tested with different data, so one hypothesis's result cannot mechanically drive another's.

```
Governing question
├── H1  Brand × category: is any brand under-capturing a growing category?   → Google Trends
├── H2  Price tier: is Kazakhstan beauty demand shifting to lower price tiers? → UN Comtrade unit values (+ CPI, if found)
└── H3  Channel: is online growth driven by frequent low-ticket purchases?    → stat.gov.kz, PwC, Kaspi 20-F
```

---

## H1: Brand × category demand capture

**Hypothesis.** At least one of the four brands is losing share of search interest relative to its own core category in Kazakhstan, even though the category itself is growing. That brand is under-capturing category growth.

**Metric** (plain English): for each pre-agreed brand–category pair, we export the brand term and the category term **in the same Google Trends request**, so they share one 0–100 scale. We then compute

- **capture ratio R** = average brand index ÷ average category index over 12 months `[calc]`,
- and compare R in 2022 with R in 2025 (calendar-year averages).

A falling R means the category's searches grow faster than the brand's.

**Pre-registered pairs** (please approve or change):

| Brand | Core category term (RU / Latin, both tested) | Why this pair |
|-------|----------------------------------------------|---------------|
| Garnier | мицеллярная вода / micellar water | Garnier's best-known skincare franchise globally |
| L'Oréal Paris | шампунь / shampoo, or краска для волос / hair dye (choose one) | The URD names haircare as CPD's biggest growth driver |
| Maybelline New York | тушь / mascara | The URD names a Maybelline mascara as a 2025 blockbuster |
| NYX Professional Makeup | помада / lipstick | URD cites NYX Lip IV. NYX volumes may be too low in Kazakhstan; see the risks below |

Category growth is cross-checked with Comtrade import value by HS subheading (2021–2025 CAGR `[calc]`) and BusinesStat's public category volumes (labelled cross-check).

**Thresholds:**
- **Confirm:**
  - at least one brand's R falls by **≥20%** (2022 → 2025);
  - its category index is flat or rising (2025 average ≥ 2022 average);
  - the result holds with both the Russian and Latin spelling.
- **Partial:** R falls by 10–20%, or the result holds for one spelling only.
- **Kill:** no brand's R falls by more than 10%, or the category itself is shrinking.

**So what if confirmed:** that brand–category cell is the focus candidate, because demand exists but the brand is not capturing it.

**Risks:**
- Brand searches include all of a brand's products, not just this category.
- Low-volume terms return zeros, and NYX may be untestable. If a pair has more than 30% zero weeks, we drop it and report that.
- Search interest is not sales.

**Clarifications to H1's rules** (recorded 2026-11-27, before any H1 capture ratio or verdict was computed. Zero-week shares for the first five files had already been seen, while choosing the rule):
- **Zero-week rule.** A week counts as zero if **either** the brand **or** the category value is 0. `<1` counts as 0. This is the conservative reading of "more than 30% of weeks are 0", chosen by the author. The share is computed over all exported weeks (26 Dec 2021 – 28 Dec 2025, 210 weeks). A spelling with more than 30% zero weeks is dropped.
- **A dropped spelling caps the brand at "partial".** If only one spelling is usable, the brand can be at most **partial**, because "holds with both spellings" cannot be shown. If neither spelling is usable, the brand is **not testable**.
- **H1 overall.** H1 is **confirmed** if at least one brand is confirmed; **partially confirmed** if none is confirmed but at least one is partial; **killed** if every testable brand is killed; **not testable** if no brand is testable.

---

## H2: Price tier (redesigned)

**The original H2 is not testable with public data.** It was "price per 100 ml across pack sizes is inconsistent vs competitors". It needs shelf prices for specific products (SKU-level), and we decided not to collect Kaspi data (gap G3).

**Redesigned hypothesis.** Kazakhstan's demand for beauty and hair products is shifting toward lower price tiers. Imports are growing faster from origins with low unit values than from origins with high unit values.

**Why imports.** Most cosmetics in Kazakhstan are imported (BusinesStat, qualitative). Import **unit value** (US$ per kg) is a standard trade-economics proxy for price level. It is only a proxy: it mixes product type, packaging weight and price.

**Metric** (plain English):
1. For HS 3304 (beauty, make-up and skin-care preparations) and HS 3305 (hair preparations), compute each partner country's unit value = import value ÷ net weight `[calc]`.
2. Using 2019–2021 as the base period, label partners **below the median unit value** as "lower-tier origins" `[calc]`.
3. Compare their share of total import value in 2019–2021 vs 2023–2025 `[calc]`.

**Thresholds:**
- **Confirm:** the lower-tier share rises by **≥5 percentage points** in both HS 3304 and HS 3305.
- **Partial:** it rises by ≥5 pp in only one of the two.
- **Kill:** the lower-tier share falls by ≥5 pp in either code. That would point to premiumisation and reverse the "mass tier" part of the Day-1 answer.

**Optional second test,** if stat.gov.kz has the data (to be verified at Gate 2): price growth for personal-care and cosmetic goods (CPI) compared with headline CPI.

**So what if confirmed:** mass and value price points (Garnier, entry Maybelline) should lead, rather than premium-positioned ranges.

**Risks** (to go in `limitations.md`):
- Origin ≠ brand. L'Oréal products may enter from any country.
- Re-exports and parallel imports.
- Within the Eurasian Economic Union, Kazakhstan's imports from Russia are recorded by statistical survey, not customs, so quality may differ.
- Weight-based unit values are distorted by packaging.

---

## H3: Channel (redesigned)

**The original H3 is not testable with public data.** It was "review velocity is concentrated in a few SKUs". It needs review counts for specific products (gap G4).

**Redesigned hypothesis.** Kazakhstan's online retail growth is driven by **more purchases at a lower value per purchase**, not by bigger baskets. That is the shopping pattern of everyday replenishment goods.

**Metric:**
1. E-commerce share of retail trend, 2022–2025 (stat.gov.kz) `[data]`.
2. Average order value trend from **two independent sources**:
   - PwC: marketplace average order value YoY `[data]`;
   - Kaspi 20-F: value per purchase = e-Commerce GMV growth ÷ e-Commerce Purchases growth, i.e. 1.16 / 1.83 − 1 ≈ −37% in 2025 `[calc]`.

**Thresholds:**
- **Confirm:**
  - the e-commerce share rises by ≥1.0 pp from 2022 to 2025;
  - average order value falls in **both** sources over the latest year.
- **Partial:** only one source shows a fall, or the share rises by less than 1.0 pp.
- **Kill:** average order value rises in both sources.

**What this can and cannot show.** It can show that online is becoming a high-frequency, low-ticket channel. It **cannot** show beauty's own online share or growth (gap G5). The step "so this favours CPD's replenishment categories" is an **inference**, and the findings will label it that way. If the PwC PDFs contain a beauty category split, that step becomes testable and we add it.

**So what if confirmed:** prioritise marketplace availability for replenishment products (shampoo, micellar water, mascara), meaning price-entry packs and multipacks. The exact pack strategy cannot be tested (gap G3), so it would be a recommendation to validate, not a finding.

---

## Explicitly not testable with public data

| Question | Why not | Gap |
|----------|---------|-----|
| Which brand has the largest share in Kazakhstan, overall or online | No public sales or share data | G1, G2 |
| Pack-price ladder vs competitors | No SKU prices | G3 |
| Assortment or content gaps on Kaspi | No SKU reviews or listings | G4 |
| Consumer motivations | No public survey | G8 |

## Sources each hypothesis depends on

| | Google Trends | UN Comtrade | stat.gov.kz | PwC | Kaspi 20-F | L'Oréal URD | World Bank | BusinesStat (public) |
|--|--|--|--|--|--|--|--|--|
| H1 | ● | ○ cross-check | | | | ○ context | | ○ cross-check |
| H2 | | ● | ○ CPI (if found) | | | | ○ deflator | ○ context |
| H3 | | | ● | ● | ● | | | |

● primary · ○ secondary. All sources listed here are approved (see `data_sources.md`).

## Open item before Gate 2

- **L'Oréal Paris core category for H1:** choose shampoo or hair dye.

---

## Gate 3 verdicts (2026-11-27)

All numbers come from `outputs/analysis_results.json` and `data/clean/derived_*.csv` (produced by `src/analysis.py`).

| | Verdict | Evidence (tag, source) |
|--|--|--|
| **H1** Brand × category | **Partially confirmed** (updated 2026-11-27, after the author's manual Trends exports) | Capture ratio R, 2022 → 2025, Russian category terms `[calc]` (Google Trends, Kazakhstan, weekly, exported 2026-11-27; `derived_h1_capture.csv`). **Garnier vs мицеллярная вода: −39.6%**, while category interest rose (avg index 20.8 → 37.8) → *partial*. **NYX vs помада: −54.6%**, category 55.2 → 57.1 → *partial*. **Maybelline vs тушь: +34.7%** → *killed*. **L'Oréal Paris vs краска для волос: not testable** (brand 0 in 208 of 210 weeks). Garnier and NYX are capped at partial because their English-term pairs failed the zero-week rule: Garnier 98% zero weeks; NYX 30.5%, just over the 30% limit (its R also fell, −67.4%). *Context:* makeup imports +29.7%/yr, hair care +24.4%/yr, skin care +23.0%/yr, 2021–25 `[calc]`, UN Comtrade |
| **H2** Trading down | **Killed** | Share of import value from below-median US$/kg origins: **HS 3304: 75.9% → 60.9% (−15.1 pts)**; **HS 3305: 95.7% → 86.5% (−9.2 pts)**, comparing 2019–21 with 2023–25 `[calc]`, UN Comtrade. Both exceed the −5 pt kill threshold. **Robustness:** all 4 sensitivity variants also give "killed". With the value-weighted median cut-off the moves are −5.4 pts (3304) and −0.1 pts (3305), so neither code shifted toward lower tiers (`derived_h2_sensitivity.csv`) |
| **H3** Channel | **Confirmed** | E-commerce share of retail: 12.5% (2022) → 14.3% (2025), **+1.8 pts** `[data]`, stat.gov.kz (published 2026-05-25). Marketplace average check: KZT 19.6k → 18.4k, **−6.1%**, H1 2024 → H1 2025 (`[data]` PwC 6M2025 p. 12; change `[calc]`). Kaspi value per purchase: **≈ −37%** in 2025 `[calc]` from Kaspi 20-F (+16% GMV, +83% purchases, PDF p. 93/106) |

**What the H2 kill means, and what it doesn't.** Kazakhstan's imports did **not** shift toward cheaper-per-kg origins. The mix moved toward higher-unit-value origins.

In HS 3304, France's share rose from 7.1% to 14.6% and Russia's fell from 39.8% to 29.4% `[calc]`. Part of this may be supply chains being rerouted after 2022, rather than consumers trading up. The data cannot separate the two (`limitations.md`). So the evidence rules out trading down, but it does **not** prove premiumisation.

**Day-1 answer, revised.**
- "Haircare and skincare": not confirmed. Makeup imports grew fastest (context only).
- "Brand focus where search lags its category": partially confirmed for **Garnier** (micellar water) and **NYX** (lipstick). Not true for Maybelline (mascara). Untestable for L'Oréal Paris.
- "Mass price points": killed.
- "Marketplaces as frequent, low-ticket purchases": confirmed for e-commerce overall; the beauty link is still an inference.

---

## H1 robustness check: local brand spellings (rule drafted 2026-12-03, before any export)

**Why.** H1 used the Latin brand name only, as pre-registered. If shoppers in Kazakhstan increasingly type a brand in Cyrillic (Гарньер rather than Garnier), a falling Latin-brand capture ratio could be a **spelling shift**, not lost demand. This check tests that before the Garnier and NYX recommendation is presented.

**Request** (one CSV per brand, three terms in the **same** request, so all share one scale; see `trends_export_protocol.md`):
1. the original Latin brand term, exactly as in H1 (replication);
2. the local spellings, joined with `+` so Google Trends sums them into one term;
3. the Russian category term used in H1.

**Measures** (calendar-year means, 2022 vs 2025, as in H1) `[calc]`:
- **R_combined** = mean(Latin + local brand) ÷ mean(category). This is the decision metric.
- R_local and R_latin, reported alongside.
- **Local share** = local ÷ (Latin + local) brand interest, 2022 and 2025. This shows directly whether searches moved between spellings.

**Usability.** The H1 zero-week rule applies to the combined brand series: a week is zero if the combined brand **or** the category is 0; more than 30% zero weeks → not testable.

**Rule.** The check can **weaken or withdraw** a result. It cannot upgrade a verdict, because it was designed after the H1 results were seen. The H1 verdicts in the Gate 3 table stand as recorded.

| Brand (H1 verdict) | Outcome | Condition on R_combined, 2022 → 2025 | Consequence |
|---|---|---|---|
| Garnier, NYX (partial) | **holds** | falls ≥ 20% and category not shrinking | Recommendation presented as is; verdict stays partial |
| | **weakened** | falls 10–20%, or falls ≥ 20% while the category shrinks | Presented with an explicit caveat |
| | **fails** | falls < 10%, or rises | Brand recommendation withdrawn: the fall was a spelling shift |
| Maybelline (killed) | **kill holds** | does not fall by ≥ 10% | No change |
| | **conflicts** | falls ≥ 10% | Reported as a conflict; verdict unchanged |
| L'Oréal Paris (not testable) | **exploratory** | R_combined reported if usable | Cannot change H1's verdict; labelled exploratory |

**Replication flag.** Google Trends samples its data, so a re-export can differ from the first one. If the new R_latin change differs from H1's by more than 10 percentage points, the result is flagged as sampling noise and both numbers are reported.

**Risks.**
- «Никс» is ambiguous (mythology, other products). The exporter notes the top *Related queries* for each local term in `EXPORT_LOG.txt`; if they are mostly not about the brand, that brand's result is labelled unreliable.
- «Лореаль» and «Loreal» also capture group-level and other-division searches, not only L'Oréal Paris.
- Summing two rounded 0–100 indices adds up to ±1 point of rounding per week.

### Robustness results (run 2026-12-03, on the author's manual exports of the same day)

**Exclusion made before any ratio was computed.** The author checked *Related queries* for «Никс» (Rising, KZ, 2022–25): «никс твич», «твич никс», «александр левин», «бруклин нетс нью йорк никс», «миа никс». These are a Twitch streamer and the New York Knicks, not the brand. The author excluded the Cyrillic NYX term and set NYX's outcome to **not testable**. The rule above said "labelled unreliable"; excluding the term is stricter. Related queries were **not** recorded for the other three local terms (`limitations.md`).

| Brand | H1 verdict | R_combined 2022 → 2025 `[calc]` | Local share | Replication (R_latin change: re-export vs H1) | Outcome |
|---|---|---|---|---|---|
| Garnier | partial | 3.91 → 1.80 (**−54.0%**); category 20.3 → 34.9 | 58% → 41% | −35.4% vs −39.6% (gap 4.1 pts) | **holds** |
| NYX | partial | — («Никс» excluded) | — | −51.1% vs −54.6% (gap 3.5 pts) | **not testable** |
| Maybelline | killed | 0.21 → 0.18 (**−11.5%**); category 48.0 → 50.1 | 30% → 9% | +16.1% vs +34.7% (gap 18.7 pts, **flagged**) | **conflicts** |
| L'Oréal Paris | not testable | 0.44 → 0.69 (+57.1%); category 67.2 → 61.7 | 99% → 99% | — | **exploratory** |

Source: Google Trends (https://www.google.com/trends), Kazakhstan, weekly, exported 2026-12-03; `data/clean/derived_h1_robustness.csv`.

**Reading.**
- Garnier's fall is **not a spelling artefact**. Its Cyrillic share fell, so searches did not move to Cyrillic.
- Maybelline's conflict is narrow (−11.5% against a −10% line), and its Latin re-export moved by 18.7 pts. H1's "killed" stands, but Maybelline is no longer presented as a benchmark.
- **H1 stays partially confirmed.** No verdict changes.
