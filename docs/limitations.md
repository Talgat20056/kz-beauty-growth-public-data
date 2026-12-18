# Limitations

What this public-data analysis **cannot** show, and how each limit affects the findings. See `data_gaps.md` for what would close each gap.

## Scope
- **No L'Oréal Kazakhstan sales, brand sales or market shares.** No finding says which brand is winning or losing in Kazakhstan (G1, G2).
- **No product-level (SKU) data.** By the author's decision, no Kaspi product pages were collected, either automatically or by hand. Pack-price architecture and assortment gaps are therefore out of scope (G3, G4).
- **H1 rests on search interest, not sales.**
  - Brand searches cover all of a brand's products, not just the paired category.
  - Trends values are relative (0–100 within each request).
  - H1 itself searched only the Latin brand names. A robustness check with Cyrillic spellings (3 Dec 2026) was added afterwards: Garnier holds. NYX could not be checked, because «Никс» searches are about a Twitch streamer and the New York Knicks (G13). L'Oréal Paris has only an exploratory signal (G14).
  - **Related queries were recorded only for «Никс».** For Гарньер + Гарнье, Мейбеллин + Мейбелин + Мэйбеллин and Лореаль + Лореаль Париж + Loreal, it was not checked that the searches are about the brand. Contamination there cannot be ruled out, though these spellings have no obvious other meaning.
  - **Trends re-exports are sampled and can differ.** Maybelline's Latin-term ratio change was +34.7% in the first export and +16.1% in the second (same terms, one week apart). Garnier (4 pts) and NYX (3.5 pts) were within the 10-pt tolerance.
  - «Лореаль» and "Loreal" also capture searches for the L'Oréal group and its other divisions.
  - Only the Russian-term pairs passed the zero-week rule. Garnier and NYX were therefore capped at "partial", because the result could not be shown for both spellings.

## UN Comtrade imports (H2, category context)
- **Imports are not consumption.** They include distributor stock-building and re-exports (e.g. to Kyrgyzstan or Uzbekistan), and they exclude local production.
- **Values are in CIF US$, at current prices.** They include freight, insurance, inflation and dollar movements. Over 2021–2025 the tenge weakened from 425.9 to 521.0 per US$ (World Bank `PA.NUS.FCRF`) `[data]`.
- **Unit value (US$/kg) is only a rough proxy for price tier.** It mixes product type (light lipsticks vs heavy shampoo bottles) and packaging weight.
- **Origin is not brand.** One brand can ship from several countries, and **supply chains rerouted after 2022** can change origin shares without any change in consumer prices or brand choice. That is why the H2 result says "no evidence of trading down", not "consumers are trading up".
- **Russia flows.** Within the Eurasian Economic Union, imports from Russia are recorded by statistical survey, not customs declarations. The H2 verdict was re-run without Russia and did not change.
- **Hair colour cannot be isolated.** It sits inside HS 330590, together with other hair preparations.
- **The latest year may change.** 2025 Comtrade figures can still be revised.

## E-commerce data (H3)
- **stat.gov.kz and PwC measure e-commerce differently** (14.3% for 2025 vs 17.1% for H1 2025). They are never combined into one series.
- **stat.gov.kz has a method break in 2022.** 2021 excludes marketplaces, so the H3 test uses 2022–2025 only.
- **Kaspi's "purchases" include e-Grocery and e-Cars.** The implied −37% value per purchase partly reflects mix, e.g. more grocery orders.
- **No public source splits e-commerce by category.** The step from "online is becoming high-frequency and low-ticket" to "this favours beauty replenishment items" is an **inference**, labelled as such.

## Other sources
- **BusinesStat:** only two publicly released figures are used, in tonnes, as a labelled cross-check. The method is not reproducible.
- **Retailer anecdotes:** the Gold Apple / Kursiv "top products" mentions are excluded (no metric, no method).
- **Mastercard study:** excluded (terms limit it to personal use). Published market estimates differ between sources; this analysis does not pick a "true" market size.

## Method choices that could be challenged
- **H2 tier cut-off.** Using the median unit value from 2019–21 was a choice. We tested three alternatives (a minimum size filter, a value-weighted median, excluding Russia), and all gave the same verdict.
- **Fixed thresholds.** The ±5 pt (H2) and 1.0 pt (H3) thresholds were set before the data was seen. They are judgement calls, not statistical significance tests.
