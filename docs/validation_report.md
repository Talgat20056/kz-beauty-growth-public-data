# Gate 2 validation report

Generated 2026-11-27 by `src/validate.py`.

## UN Comtrade (Kazakhstan imports, HS 3304 / 3305)

- Partner-level rows: 921 (2018–2025); partners per HS-year: 45–69
- Missing value: 0; missing/zero net weight: 0; weight flagged as estimated: 1
- Partner sum vs World total: max abs gap 0.00% (should be ~0; confirms no partner rows were lost)
- HS6 world rows: 72 (9 subheadings × 8 years expected = 72)
- `isReported` flag false on all rows: True (Comtrade marks standardised data this way; values are still Kazakhstan's own reports)

| HS | year | World US$ m | partner sum US$ m | gap % |
|---|---|---|---|---|
| 3304 | 2018 | 101.5 | 101.5 | 0.00 |
| 3304 | 2019 | 127.8 | 127.8 | 0.00 |
| 3304 | 2020 | 113.0 | 113.0 | 0.00 |
| 3304 | 2021 | 149.1 | 149.1 | 0.00 |
| 3304 | 2022 | 192.8 | 192.8 | -0.00 |
| 3304 | 2023 | 233.5 | 233.5 | 0.00 |
| 3304 | 2024 | 281.3 | 281.3 | 0.00 |
| 3304 | 2025 | 330.7 | 330.7 | 0.00 |
| 3305 | 2018 | 82.7 | 82.7 | -0.00 |
| 3305 | 2019 | 82.8 | 82.8 | 0.00 |
| 3305 | 2020 | 74.1 | 74.1 | 0.00 |
| 3305 | 2021 | 88.8 | 88.8 | 0.00 |
| 3305 | 2022 | 115.6 | 115.6 | 0.00 |
| 3305 | 2023 | 178.2 | 178.2 | 0.00 |
| 3305 | 2024 | 165.9 | 165.9 | 0.00 |
| 3305 | 2025 | 212.9 | 212.9 | 0.00 |

Unit value (US$/kg) distribution across partner-years (sanity range):

|   hs |   count |   mean |   std |   min |   5% |   50% |   95% |    max |
|-----:|--------:|-------:|------:|------:|-----:|------:|------:|-------:|
| 3304 |     512 |   47.9 |  86   |   0.5 |  3.1 |  25   | 133.8 | 1340.1 |
| 3305 |     409 |   15.5 |  51.4 |   0.8 |  1.7 |   6.7 |  37.9 |  796.8 |

## World Bank WDI

- Rows: 132

| country   | indicator      |   min |   max |   count |
|:----------|:---------------|------:|------:|--------:|
| KAZ       | FP.CPI.TOTL.ZG |  2015 |  2025 |      11 |
| KAZ       | NY.GDP.PCAP.CD |  2015 |  2025 |      11 |
| KAZ       | PA.NUS.FCRF    |  2015 |  2025 |      11 |
| KAZ       | SP.POP.TOTL    |  2015 |  2025 |      11 |
| KGZ       | FP.CPI.TOTL.ZG |  2015 |  2025 |      11 |
| KGZ       | NY.GDP.PCAP.CD |  2015 |  2025 |      11 |
| KGZ       | PA.NUS.FCRF    |  2015 |  2025 |      11 |
| KGZ       | SP.POP.TOTL    |  2015 |  2025 |      11 |
| UZB       | FP.CPI.TOTL.ZG |  2015 |  2025 |      11 |
| UZB       | NY.GDP.PCAP.CD |  2015 |  2025 |      11 |
| UZB       | PA.NUS.FCRF    |  2015 |  2025 |      11 |
| UZB       | SP.POP.TOTL    |  2015 |  2025 |      11 |

## stat.gov.kz e-commerce

- Rows: 15; missing values: 0
- 2024 = 14.1% and 2025 = 14.3% match the publication text: True
- Method break: 2021 excludes marketplaces (flag `includes_marketplaces`)

## Hand-entered figures (`data/clean/manual_figures.csv`)

- Rows: 38; every row has url + location + as_of + tag: True
- Cross-check PwC: 162.2/86.7 − 1 = 87% transactions growth (PDF says +87%); 21.2/27.9 − 1 = -24% average check (PDF says −24%)

## Not acquired

- **Google Trends**: not collected. The approved method is a manual export from the web UI by the project owner; automated access is ruled out (robots.txt / Google ToS). H1 is therefore not testable in this run (see `data_gaps.md` G10).
- **stat.gov.kz CPI for personal-care goods, population by region**: not acquired in this run (no working file link verified). H2's optional second test is skipped.
