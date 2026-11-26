"""Gate 2: download public data into data/raw/ (git-ignored).

Sources (all approved in docs/data_sources.md):
  - UN Comtrade public preview API: Kazakhstan imports, HS 3304 / 3305 (+ subheadings)
  - World Bank WDI API (CC BY 4.0): macro context for KZ / UZ / KG
  - stat.gov.kz: e-commerce share of retail trade (.xlsx)

Run:  .venv/bin/python -m src.acquire
"""
from __future__ import annotations

import json
import time
from datetime import date
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
UA = {"User-Agent": "student-research-script/0.1 (public data; non-commercial)"}

COMTRADE_URL = "https://comtradeapi.un.org/public/v1/preview/C/A/HS"
COMTRADE_PARTNERS = "https://comtradeapi.un.org/files/v1/app/reference/partnerAreas.json"
KZ = 398  # UN M49 code for Kazakhstan
YEARS = list(range(2018, 2026))
HS4 = ["3304", "3305"]
HS6 = ["330410", "330420", "330430", "330491", "330499",
       "330510", "330520", "330530", "330590"]

WB_URL = "https://api.worldbank.org/v2/country/{c}/indicator/{i}?format=json&per_page=200&date=2015:2025"
WB_COUNTRIES = ["KAZ", "UZB", "KGZ"]
WB_INDICATORS = {
    "NY.GDP.PCAP.CD": "GDP per capita (current US$)",
    "SP.POP.TOTL": "Population, total",
    "FP.CPI.TOTL.ZG": "Inflation, consumer prices (annual %)",
    "PA.NUS.FCRF": "Official exchange rate (LCU per US$, period average)",
}

STAT_ECOM_XLSX = ("https://stat.gov.kz/upload/iblock/e95/3p84rdz3z9un62x7qyo2d3ti1612tie8/"
                  "Таблица-1 рус.xlsx")


def _get(url: str, **kw) -> requests.Response:
    r = requests.get(url, headers=UA, timeout=90, **kw)
    r.raise_for_status()
    return r


def fetch_comtrade() -> None:
    out = RAW / "comtrade"
    out.mkdir(parents=True, exist_ok=True)
    (out / "partnerAreas.json").write_bytes(_get(COMTRADE_PARTNERS).content)
    # HS4 by partner (all partners) - one call per year to stay under the 500-row preview cap
    for y in YEARS:
        r = _get(COMTRADE_URL, params={"reporterCode": KZ, "period": y, "cmdCode": ",".join(HS4),
                                       "flowCode": "M", "partner2Code": 0, "customsCode": "C00",
                                       "motCode": 0})
        (out / f"hs4_by_partner_{y}.json").write_text(r.text)
        time.sleep(2)
    # HS6 subheadings, partner = World only
    r = _get(COMTRADE_URL, params={"reporterCode": KZ, "period": ",".join(map(str, YEARS)),
                                   "cmdCode": ",".join(HS6), "flowCode": "M", "partnerCode": 0,
                                   "partner2Code": 0, "customsCode": "C00", "motCode": 0})
    (out / "hs6_world.json").write_text(r.text)


def fetch_worldbank() -> None:
    out = RAW / "worldbank"
    out.mkdir(parents=True, exist_ok=True)
    for c in WB_COUNTRIES:
        for i in WB_INDICATORS:
            r = _get(WB_URL.format(c=c, i=i))
            (out / f"{c}_{i}.json").write_text(r.text)
            time.sleep(0.5)


def fetch_stat_kz() -> None:
    out = RAW / "statkz"
    out.mkdir(parents=True, exist_ok=True)
    (out / "ecommerce_share_table1_ru.xlsx").write_bytes(_get(STAT_ECOM_XLSX).content)


def main() -> None:
    log = {"retrieved": date.today().isoformat()}
    for name, fn in [("comtrade", fetch_comtrade), ("worldbank", fetch_worldbank),
                     ("statkz", fetch_stat_kz)]:
        try:
            fn()
            log[name] = "ok"
        except Exception as e:  # keep going; failures are logged and reported
            log[name] = f"FAILED: {e}"
        print(name, log[name])
    (RAW / "acquire_log.json").write_text(json.dumps(log, indent=2))


if __name__ == "__main__":
    main()
