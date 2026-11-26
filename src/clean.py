"""Gate 2: turn data/raw/ into tidy long tables.

Outputs
  data/interim/comtrade_hs4_partner.csv  partner-level Comtrade rows (git-ignored: raw-equivalent,
                                          Comtrade licence restricts re-dissemination)
  data/interim/comtrade_hs6_world.csv    Kazakhstan total imports by HS6 subheading (git-ignored)
  data/clean/worldbank.csv               World Bank WDI, long format (CC BY 4.0)
  data/clean/statkz_ecommerce.csv        stat.gov.kz e-commerce indicators, long format
  data/clean/manual_figures.csv          hand-entered figures from filings/reports (committed as-is)

Run:  .venv/bin/python -m src.clean
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, INTERIM, CLEAN = ROOT / "data" / "raw", ROOT / "data" / "interim", ROOT / "data" / "clean"

COMTRADE_SRC = "UN Comtrade public API (comtradeapi.un.org), reporter Kazakhstan, imports, CIF US$"
WB_SRC = "World Bank WDI API (api.worldbank.org), CC BY 4.0"
STAT_SRC = ("stat.gov.kz, 'E-commerce in the Republic of Kazakhstan (2025)', Table 1, "
            "https://stat.gov.kz/en/industries/economy/local-market/publications/488906/")


# ---------- generic helpers (unit-tested) ----------

def to_number(x) -> float:
    """Parse numbers as they appear in stat.gov.kz sheets: '2 439 821,5', '12,5', 3.6, '2022*'."""
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return float("nan")
    if isinstance(x, (int, float)):
        return float(x)
    s = str(x).replace("\xa0", "").replace(" ", "").replace("*", "").replace(",", ".")
    return float(s) if re.fullmatch(r"-?\d+(\.\d+)?", s) else float("nan")


def unit_value(value_usd: pd.Series, net_kg: pd.Series) -> pd.Series:
    """US$ per kg; NaN where weight is missing or zero (never divide by zero)."""
    kg = net_kg.where(net_kg > 0)
    return value_usd / kg


# ---------- Comtrade ----------

def _partner_names() -> dict[int, str]:
    ref = json.loads((RAW / "comtrade" / "partnerAreas.json").read_text())["results"]
    return {int(r["id"]): r["text"].strip() for r in ref}


def comtrade_rows(records: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(records)
    keep = {"refYear": "year", "cmdCode": "hs", "partnerCode": "partner_code",
            "primaryValue": "value_usd", "netWgt": "net_kg", "isReported": "is_reported",
            "isNetWgtEstimated": "kg_estimated"}
    return df[list(keep)].rename(columns=keep)


def clean_comtrade() -> tuple[pd.DataFrame, pd.DataFrame]:
    names = _partner_names()
    recs = []
    for f in sorted((RAW / "comtrade").glob("hs4_by_partner_*.json")):
        recs += json.loads(f.read_text())["data"]
    hs4 = comtrade_rows(recs)
    hs4["partner"] = hs4["partner_code"].map(names).fillna("unknown")
    hs4["unit_value_usd_kg"] = unit_value(hs4["value_usd"], hs4["net_kg"])
    hs4["source"] = COMTRADE_SRC
    hs6 = comtrade_rows(json.loads((RAW / "comtrade" / "hs6_world.json").read_text())["data"])
    hs6["unit_value_usd_kg"] = unit_value(hs6["value_usd"], hs6["net_kg"])
    hs6["source"] = COMTRADE_SRC
    return hs4, hs6


# ---------- World Bank ----------

def clean_worldbank() -> pd.DataFrame:
    rows = []
    for f in sorted((RAW / "worldbank").glob("*.json")):
        payload = json.loads(f.read_text())
        for r in payload[1] or []:
            rows.append({"country": r["countryiso3code"], "indicator": r["indicator"]["id"],
                         "indicator_name": r["indicator"]["value"], "year": int(r["date"]),
                         "value": r["value"], "source": WB_SRC})
    return pd.DataFrame(rows).dropna(subset=["value"]).sort_values(["country", "indicator", "year"])


# ---------- stat.gov.kz ----------

def clean_statkz_ecom(path: Path | None = None) -> pd.DataFrame:
    x = pd.read_excel(path or RAW / "statkz" / "ecommerce_share_table1_ru.xlsx", header=None)
    hdr_row = x.index[x.apply(lambda r: r.astype(str).str.contains("2021").any(), axis=1)][0]
    years = {c: int(to_number(v)) for c, v in x.loc[hdr_row].items() if pd.notna(to_number(v))}
    labels = {
        "Объем электронной коммерции (розничная": ("ecom_retail_value", "KZT mn"),
        "Доля электронной торговли": ("ecom_share_of_retail", "%"),
        "Объем электронной коммерции (услуги)": ("ecom_services_value", "KZT mn"),
    }
    rows = []
    for _, r in x.iloc[hdr_row + 1:].iterrows():
        label = str(r[0])
        key = next((v for k, v in labels.items() if label.startswith(k)), None)
        if not key:
            continue
        for c, y in years.items():
            rows.append({"indicator": key[0], "unit": key[1], "year": y, "value": to_number(r[c]),
                         "includes_marketplaces": y >= 2022, "source": STAT_SRC,
                         "as_of": "2026-05-25 (publication date)"})
    return pd.DataFrame(rows)


def main() -> None:
    INTERIM.mkdir(parents=True, exist_ok=True)
    CLEAN.mkdir(parents=True, exist_ok=True)
    hs4, hs6 = clean_comtrade()
    hs4.to_csv(INTERIM / "comtrade_hs4_partner.csv", index=False)
    hs6.to_csv(INTERIM / "comtrade_hs6_world.csv", index=False)
    clean_worldbank().to_csv(CLEAN / "worldbank.csv", index=False)
    clean_statkz_ecom().to_csv(CLEAN / "statkz_ecommerce.csv", index=False)
    print("clean: done")


if __name__ == "__main__":
    main()
