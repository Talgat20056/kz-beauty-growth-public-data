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

---

## Robustness check: local brand spellings (added 2026-12-03)

Rule and thresholds: `hypothesis_tree.md`, section "H1 robustness check". Same fixed settings as above (Kazakhstan · 2022-01-01 to 2025-12-31 · All categories · Web search).

**Four requests, three terms each, in this order.** Type each "+" term exactly as shown, as **one** search term: Google Trends then adds the spellings together.

| File name (save to `data/raw/trends/robustness/`) | Term 1 (H1's Latin brand) | Term 2 (local spellings, one term) | Term 3 (H1's category) |
|---|---|---|---|
| `garnier_local.csv` | Garnier | Гарньер + Гарнье | мицеллярная вода |
| `lorealparis_local.csv` | L'Oreal Paris | Лореаль + Лореаль Париж + Loreal | краска для волос |
| `maybelline_local.csv` | Maybelline | Мейбеллин + Мейбелин + Мэйбеллин | тушь |
| `nyx_local.csv` | NYX | Никс | помада |

**For each request, also note in `EXPORT_LOG.txt`:** the export time, and the top 3 *Related queries* for term 2 (in its own single-term view, if the combined view does not show them). This tells us whether «Никс» and the others are about the brand.

Then run:  `.venv/bin/python -m src.trends --robustness`
