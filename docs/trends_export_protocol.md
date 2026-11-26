# Google Trends manual export protocol (for H1)

Automated access is not allowed (robots.txt disallows `/explore?`; Google ToS). Export by hand from https://trends.google.com.

**Fixed settings for every export:** Region = Kazakhstan · Period = 2022-01-01 to 2025-12-31 (custom) · Category = All categories · Search type = Web search.

**Requests** (one request = one CSV; brand and category terms must be in the **same** request):

| File name (save to `data/raw/trends/`) | Terms in the request |
|---|---|
| `garnier_ru.csv` | Garnier, мицеллярная вода |
| `garnier_lat.csv` | Garnier, micellar water |
| `lorealparis_ru.csv` | L'Oreal Paris, краска для волос |
| `lorealparis_lat.csv` | L'Oreal Paris, hair dye |
| `maybelline_ru.csv` | Maybelline, тушь |
| `maybelline_lat.csv` | Maybelline, mascara |
| `nyx_ru.csv` | NYX, помада |
| `nyx_lat.csv` | NYX, lipstick |

Use "Download" (CSV icon) on the *Interest over time* chart. Do not edit the files. Record the export date in `data/raw/trends/EXPORT_LOG.txt`.

**Citation:** Data source: Google Trends (https://www.google.com/trends).

**Pre-registered rules** (from `hypothesis_tree.md`): R = mean(brand)/mean(category) per calendar year; compare 2022 vs 2025. Drop a pair if more than 30% of weeks are 0 (`<1` counts as 0).
