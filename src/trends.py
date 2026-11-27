"""H1: brand x category capture ratio from manual Google Trends exports.

Reads data/raw/trends/<pair>_<ru|lat>.csv (see docs/trends_export_protocol.md).
Data source: Google Trends (https://www.google.com/trends).

Run:  .venv/bin/python -m src.trends
"""
from __future__ import annotations

import io
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TRENDS = ROOT / "data" / "raw" / "trends"
PAIRS = {"garnier": "Garnier", "lorealparis": "L'Oréal Paris", "maybelline": "Maybelline New York",
         "nyx": "NYX Professional Makeup"}
CONFIRM_DROP, PARTIAL_DROP, MAX_ZERO_SHARE = 0.20, 0.10, 0.30


def read_trends_csv(path_or_text) -> pd.DataFrame:
    """Parse a Trends 'Interest over time' CSV (old and new export layouts).

    Returns columns: date, brand, category (in the order the terms appear: brand first).
    '<1' is treated as 0, as pre-registered.
    """
    text = Path(path_or_text).read_text(encoding="utf-8-sig") if isinstance(path_or_text, Path) else path_or_text
    lines = text.splitlines()
    start = next(i for i, ln in enumerate(lines)
                 if ln.split(",")[0].strip().lower() in {"week", "day", "month", "time", "date"})
    df = pd.read_csv(io.StringIO("\n".join(lines[start:])))
    if df.shape[1] != 3:
        raise ValueError(f"expected 1 date + 2 term columns, got {list(df.columns)}")
    df.columns = ["date", "brand", "category"]
    for c in ("brand", "category"):
        df[c] = pd.to_numeric(df[c].astype(str).str.replace("<1", "0", regex=False), errors="coerce")
    df["date"] = pd.to_datetime(df["date"])
    return df.dropna()


def capture_ratio(df: pd.DataFrame, year: int) -> float:
    """R = mean brand index / mean category index within one calendar year (same request = same scale)."""
    y = df[df.date.dt.year == year]
    if y.empty or y.category.mean() == 0:
        return float("nan")
    return y.brand.mean() / y.category.mean()


def zero_share(df: pd.DataFrame) -> float:
    return float(((df.brand == 0) | (df.category == 0)).mean())


def pair_result(df: pd.DataFrame, y0: int = 2022, y1: int = 2025) -> dict:
    r0, r1 = capture_ratio(df, y0), capture_ratio(df, y1)
    cat0 = df[df.date.dt.year == y0].category.mean()
    cat1 = df[df.date.dt.year == y1].category.mean()
    return {"r_2022": r0, "r_2025": r1, "r_change": r1 / r0 - 1 if r0 else float("nan"),
            "category_2022": cat0, "category_2025": cat1, "category_not_shrinking": bool(cat1 >= cat0),
            "zero_share": zero_share(df), "usable": zero_share(df) <= MAX_ZERO_SHARE}


def pair_verdict(ru: dict | None, lat: dict | None) -> str:
    """Per brand, using both spellings as pre-registered."""
    usable = [r for r in (ru, lat) if r and r["usable"]]
    if not usable:
        return "not testable (too many zero weeks)"
    confirm = [r["r_change"] <= -CONFIRM_DROP and r["category_not_shrinking"] for r in usable]
    if len(usable) == 2 and all(confirm):
        return "confirmed"
    if any(confirm) or any(r["r_change"] <= -PARTIAL_DROP for r in usable):
        return "partial"
    return "killed"


def h1_verdict(brand_verdicts: dict[str, str]) -> str:
    v = list(brand_verdicts.values())
    if all(x.startswith("not testable") for x in v):
        return "not testable with available data"
    if "confirmed" in v:
        return "confirmed"
    if "partial" in v:
        return "partially confirmed"
    return "killed"


def run() -> dict:
    out = {}
    for key in PAIRS:
        res = {}
        for sp in ("ru", "lat"):
            f = TRENDS / f"{key}_{sp}.csv"
            res[sp] = pair_result(read_trends_csv(f)) if f.exists() else None
        out[key] = {**res, "verdict": pair_verdict(res["ru"], res["lat"])}
    out["h1_verdict"] = h1_verdict({k: out[k]["verdict"] for k in PAIRS})
    return out


if __name__ == "__main__":
    missing = [f"{k}_{s}.csv" for k in PAIRS for s in ("ru", "lat") if not (TRENDS / f"{k}_{s}.csv").exists()]
    if missing:
        raise SystemExit(f"Missing Trends exports in {TRENDS}: {missing}")
    print(json.dumps(run(), indent=2, default=float))
