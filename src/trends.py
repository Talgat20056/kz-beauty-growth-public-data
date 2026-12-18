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


def read_trends_terms(path_or_text, names: list[str]) -> pd.DataFrame:
    """Parse a Trends 'Interest over time' CSV (old and new export layouts) with len(names) terms.

    Returns columns: date, *names (in the order the terms appear in the request).
    '<1' is treated as 0, as pre-registered.
    """
    text = Path(path_or_text).read_text(encoding="utf-8-sig") if isinstance(path_or_text, Path) else path_or_text
    lines = text.splitlines()
    start = next(i for i, ln in enumerate(lines)
                 if ln.split(",")[0].strip().lower() in {"week", "day", "month", "time", "date"})
    df = pd.read_csv(io.StringIO("\n".join(lines[start:])))
    if df.shape[1] != len(names) + 1:
        raise ValueError(f"expected 1 date + {len(names)} term columns, got {list(df.columns)}")
    df.columns = ["date", *names]
    for c in names:
        df[c] = pd.to_numeric(df[c].astype(str).str.replace("<1", "0", regex=False), errors="coerce")
    df["date"] = pd.to_datetime(df["date"])
    return df.dropna()


def read_trends_csv(path_or_text) -> pd.DataFrame:
    """H1 two-term export: columns date, brand, category (brand first)."""
    return read_trends_terms(path_or_text, ["brand", "category"])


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


# ---- Robustness check: local brand spellings (docs/hypothesis_tree.md, rule drafted 2026-12-03) ----
# One request per brand: [H1's Latin brand term, local spellings joined with " + ", H1's Russian category term].
ROBUST = TRENDS / "robustness"
LOCAL_TERMS = {
    "garnier": ("Garnier", "Гарньер + Гарнье", "мицеллярная вода"),
    "lorealparis": ("L'Oreal Paris", "Лореаль + Лореаль Париж + Loreal", "краска для волос"),
    "maybelline": ("Maybelline", "Мейбеллин + Мейбелин + Мэйбеллин", "тушь"),
    "nyx": ("NYX", "Никс", "помада"),
}
REPLICATION_TOLERANCE = 0.10   # flag if new R_latin change differs from H1's by > 10 pts
# Local terms whose Related queries show they are not about the brand (author's decision, 2026-12-03,
# made before any robustness ratio was computed; see data/raw/trends/EXPORT_LOG.txt).
EXCLUDED_LOCAL = {"nyx": "«Никс» related queries are a Twitch streamer and the New York Knicks, not the brand"}


def exclude_local(res: dict, reason: str) -> dict:
    """Drop every local/combined metric; keep the Latin-term replication."""
    kept = {k: v for k, v in res.items() if "local" not in k and "combined" not in k
            and k not in ("zero_share", "usable")}
    return {**kept, "usable": False, "excluded_reason": reason}


def _year_mean(df: pd.DataFrame, col: str, year: int) -> float:
    return df.loc[df.date.dt.year == year, col].mean()


def robustness_result(df: pd.DataFrame, y0: int = 2022, y1: int = 2025) -> dict:
    """df columns: date, latin, local, category (one request, one scale)."""
    df = df.assign(combined=df.latin + df.local)
    out = {}
    for col in ("latin", "local", "combined"):
        r0, r1 = (_year_mean(df, col, y) / _year_mean(df, "category", y) for y in (y0, y1))
        out[f"r_{col}_{y0}"], out[f"r_{col}_{y1}"] = r0, r1
        out[f"r_{col}_change"] = r1 / r0 - 1 if r0 else float("nan")
    for y in (y0, y1):
        comb = _year_mean(df, "combined", y)
        out[f"local_share_{y}"] = _year_mean(df, "local", y) / comb if comb else float("nan")
    cat0, cat1 = _year_mean(df, "category", y0), _year_mean(df, "category", y1)
    zs = float(((df.combined == 0) | (df.category == 0)).mean())
    return {**out, "category_2022": cat0, "category_2025": cat1, "category_not_shrinking": bool(cat1 >= cat0),
            "zero_share": zs, "usable": zs <= MAX_ZERO_SHARE}


def robustness_outcome(h1_brand_verdict: str, res: dict) -> str:
    """Can weaken or withdraw an H1 result, never upgrade it (see hypothesis_tree.md)."""
    if h1_brand_verdict.startswith("not testable"):
        return "exploratory"
    if "excluded_reason" in res:
        return "not testable (local term contaminated)"
    if not res["usable"]:
        return "not testable"
    change = res["r_combined_change"]
    if h1_brand_verdict == "killed":
        return "conflicts" if change <= -PARTIAL_DROP else "kill holds"
    if change <= -CONFIRM_DROP and res["category_not_shrinking"]:
        return "holds"
    if change <= -PARTIAL_DROP:
        return "weakened"
    return "fails"


def run_robustness() -> dict:
    h1 = run()
    out = {}
    for key, terms in LOCAL_TERMS.items():
        f = ROBUST / f"{key}_local.csv"
        if not f.exists():
            out[key] = {"status": "export missing", "file": str(f.relative_to(ROOT)), "terms": terms}
            continue
        res = robustness_result(read_trends_terms(f, ["latin", "local", "category"]))
        if key in EXCLUDED_LOCAL:
            res = exclude_local(res, EXCLUDED_LOCAL[key])
        h1_ru = h1[key]["ru"]
        gap = abs(res["r_latin_change"] - h1_ru["r_change"]) if h1_ru and h1_ru["usable"] else float("nan")
        out[key] = {**res, "terms": terms, "h1_verdict": h1[key]["verdict"],
                    "h1_r_change_ru": h1_ru["r_change"] if h1_ru else float("nan"),
                    "replication_gap": gap, "replication_flag": bool(gap > REPLICATION_TOLERANCE),
                    "outcome": robustness_outcome(h1[key]["verdict"], res)}
    return out


if __name__ == "__main__":
    import sys

    missing = [f"{k}_{s}.csv" for k in PAIRS for s in ("ru", "lat") if not (TRENDS / f"{k}_{s}.csv").exists()]
    if missing:
        raise SystemExit(f"Missing Trends exports in {TRENDS}: {missing}")
    print(json.dumps(run_robustness() if "--robustness" in sys.argv else run(), indent=2, default=float,
                     ensure_ascii=False))
