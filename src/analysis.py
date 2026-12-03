"""Gate 3: test H1-H3 against the pre-registered thresholds in docs/hypothesis_tree.md.

Outputs (all derived aggregates - safe to commit under the Comtrade licence):
  data/clean/derived_h2_tier_shares.csv
  data/clean/derived_h2_sensitivity.csv
  data/clean/derived_hs6_growth.csv
  data/clean/derived_import_totals.csv
  outputs/analysis_results.json

Run:  .venv/bin/python -m src.analysis
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INTERIM, CLEAN, OUT = ROOT / "data" / "interim", ROOT / "data" / "clean", ROOT / "outputs"

BASE = (2019, 2020, 2021)
RECENT = (2023, 2024, 2025)
H2_THRESHOLD_PP = 5.0
H3_SHARE_THRESHOLD_PP = 1.0

HS6_LABELS = {
    "330410": "Lip make-up", "330420": "Eye make-up", "330430": "Manicure / pedicure",
    "330491": "Powders", "330499": "Skin care & other beauty", "330510": "Shampoos",
    "330520": "Perming / straightening", "330530": "Hair lacquers",
    "330590": "Other hair prep. (incl. colour)",
}
HS6_GROUP = {"330410": "Makeup", "330420": "Makeup", "330491": "Makeup", "330430": "Nails",
             "330499": "Skin care", "330510": "Hair care", "330520": "Hair care",
             "330530": "Hair care", "330590": "Hair care"}


# ---------- pure calculation functions (unit-tested) ----------

def cagr(start: float, end: float, years: int) -> float:
    """Compound annual growth rate: the constant yearly growth that turns start into end."""
    if start <= 0 or years <= 0:
        raise ValueError("start must be > 0 and years > 0")
    return (end / start) ** (1 / years) - 1


def classify_tiers(partners: pd.DataFrame, base_years=BASE, min_base_value: float = 0.0,
                   weighted_median: bool = False) -> pd.Series:
    """Label each partner 'lower' or 'higher' tier by its base-period unit value (US$/kg).

    Base unit value = total base-period value / total base-period kg (pooling the years
    smooths one-off spikes). Partners below the median are 'lower'. Partners with no base
    imports are left unclassified (absent from the result).
    """
    b = partners[partners.year.isin(base_years)]
    g = b.groupby("partner_code")[["value_usd", "net_kg"]].sum()
    g = g[(g.net_kg > 0) & (g.value_usd > min_base_value)]
    uv = g.value_usd / g.net_kg
    if weighted_median:  # median of the value distribution, not of the country count
        s = pd.DataFrame({"uv": uv, "w": g.value_usd}).sort_values("uv")
        cut = s.uv[s.w.cumsum() >= s.w.sum() / 2].iloc[0]
    else:
        cut = uv.median()
    return pd.Series(["lower" if v < cut else "higher" for v in uv], index=uv.index, name="tier")


def tier_shares(partners: pd.DataFrame, tiers: pd.Series, periods: dict[str, tuple]) -> pd.DataFrame:
    """Share of total import value (all partners) by tier for each named period."""
    df = partners.copy()
    df["tier"] = df.partner_code.map(tiers).fillna("unclassified")
    rows = []
    for name, years in periods.items():
        p = df[df.year.isin(years)]
        tot = p.value_usd.sum()
        for t, v in p.groupby("tier").value_usd.sum().items():
            rows.append({"period": name, "tier": t, "value_usd": v, "share_pct": 100 * v / tot})
    return pd.DataFrame(rows)


def h2_verdict(change_pp_by_hs: dict[str, float], thr: float = H2_THRESHOLD_PP) -> str:
    vals = list(change_pp_by_hs.values())
    if any(v <= -thr for v in vals):
        return "killed"
    if all(v >= thr for v in vals):
        return "confirmed"
    if any(v >= thr for v in vals):
        return "partially confirmed"
    return "killed"  # neither code moved >= thr toward lower tiers: no evidence of trading down


def implied_value_per_purchase_change(gmv_growth: float, purchases_growth: float) -> float:
    """(1+g_GMV)/(1+g_purchases) - 1. Growth factors divide; percentages do not subtract."""
    return (1 + gmv_growth) / (1 + purchases_growth) - 1


def h3_verdict(share_change_pp: float, aov_changes: list[float],
               thr: float = H3_SHARE_THRESHOLD_PP) -> str:
    falls = [c < 0 for c in aov_changes]
    if all(c > 0 for c in aov_changes):
        return "killed"
    if share_change_pp >= thr and all(falls):
        return "confirmed"
    return "partially confirmed"


# ---------- pipeline ----------

def run() -> dict:
    hs4 = pd.read_csv(INTERIM / "comtrade_hs4_partner.csv", dtype={"hs": str})
    hs6 = pd.read_csv(INTERIM / "comtrade_hs6_world.csv", dtype={"hs": str})
    man = pd.read_csv(CLEAN / "manual_figures.csv").set_index("id")
    st = pd.read_csv(CLEAN / "statkz_ecommerce.csv")
    wb = pd.read_csv(CLEAN / "worldbank.csv")
    res: dict = {"base_years": BASE, "recent_years": RECENT}

    # ---- import totals (context) ----
    world = hs4[hs4.partner_code == 0][["hs", "year", "value_usd", "net_kg"]].copy()
    world["unit_value_usd_kg"] = world.value_usd / world.net_kg
    world.to_csv(CLEAN / "derived_import_totals.csv", index=False)
    w = world.set_index(["hs", "year"]).value_usd
    res["imports_cagr_2021_2025"] = {h: cagr(w[(h, 2021)], w[(h, 2025)], 4) for h in ("3304", "3305")}
    res["imports_usd_m"] = {f"{h}_{y}": round(w[(h, y)] / 1e6, 1) for h in ("3304", "3305") for y in (2021, 2025)}

    # ---- H2 ----
    partners = hs4[hs4.partner_code != 0]
    periods = {"2019-2021": BASE, "2023-2025": RECENT}
    shares_all, change, sens = [], {}, []
    variants = {"pre-registered (all partners, simple median)": {},
                "partners with base imports > US$100k": {"min_base_value": 1e5},
                "value-weighted median cut-off": {"weighted_median": True},
                "excluding Russia (EAEU survey-recorded flows)": {"drop": [643]}}
    for h in ("3304", "3305"):
        p = partners[partners.hs == h]
        for vname, kw in variants.items():
            pp = p[~p.partner_code.isin(kw.get("drop", []))]
            tiers = classify_tiers(pp, min_base_value=kw.get("min_base_value", 0.0),
                                   weighted_median=kw.get("weighted_median", False))
            ts = tier_shares(pp, tiers, periods)
            low = ts[ts.tier == "lower"].set_index("period").share_pct.reindex(periods).fillna(0)
            d = low["2023-2025"] - low["2019-2021"]
            sens.append({"hs": h, "variant": vname, "lower_share_base_pct": low["2019-2021"],
                         "lower_share_recent_pct": low["2023-2025"], "change_pp": d,
                         "n_lower": int((tiers == "lower").sum()), "n_higher": int((tiers == "higher").sum())})
            if vname.startswith("pre-registered"):
                change[h] = d
                ts.insert(0, "hs", h)
                shares_all.append(ts)
    pd.concat(shares_all).to_csv(CLEAN / "derived_h2_tier_shares.csv", index=False)
    sens_df = pd.DataFrame(sens)
    sens_df.to_csv(CLEAN / "derived_h2_sensitivity.csv", index=False)
    res["h2"] = {"change_pp": change, "verdict": h2_verdict(change),
                 "sensitivity_verdicts": {v: h2_verdict(dict(zip(g.hs, g.change_pp)))
                                          for v, g in sens_df.groupby("variant")}}

    # top origins (aggregated shares only)
    top = []
    for h in ("3304", "3305"):
        p = partners[(partners.hs == h) & partners.year.isin(RECENT)]
        tot = p.value_usd.sum()
        g = p.groupby("partner").agg(value_usd=("value_usd", "sum"), kg=("net_kg", "sum"))
        g["share_pct"] = 100 * g.value_usd / tot
        g["unit_value_usd_kg"] = g.value_usd / g.kg
        for name, r in g.sort_values("value_usd", ascending=False).head(8).iterrows():
            top.append({"hs": h, "period": "2023-2025", "partner": name,
                        "share_pct": round(r.share_pct, 1), "unit_value_usd_kg": round(r.unit_value_usd_kg, 1)})
    pd.DataFrame(top).to_csv(CLEAN / "derived_top_origins.csv", index=False)

    # ---- H1 context: category growth from HS6 ----
    v6 = hs6.pivot_table(index="hs", columns="year", values="value_usd", aggfunc="sum")
    g6 = pd.DataFrame({"hs6": v6.index, "label": [HS6_LABELS[c] for c in v6.index],
                       "group": [HS6_GROUP[c] for c in v6.index],
                       "value_2021_usd_m": (v6[2021] / 1e6).round(1).values,
                       "value_2025_usd_m": (v6[2025] / 1e6).round(1).values})
    g6["cagr_2021_2025_pct"] = [round(100 * cagr(a, b, 4), 1) for a, b in zip(v6[2021], v6[2025])]
    grp = hs6.assign(group=hs6.hs.map(HS6_GROUP)).pivot_table(index="group", columns="year",
                                                              values="value_usd", aggfunc="sum")
    res["h1_context_group_cagr_2021_2025"] = {gname: cagr(r[2021], r[2025], 4) for gname, r in grp.iterrows()}
    g6.to_csv(CLEAN / "derived_hs6_growth.csv", index=False)
    from src import trends  # H1: Google Trends capture ratios (manual exports in data/raw/trends/)
    if all((trends.TRENDS / f"{k}_{s}.csv").exists() for k in trends.PAIRS for s in ("ru", "lat")):
        t = trends.run()
        rows = [{"brand": trends.PAIRS[k], "spelling": s, **t[k][s], "brand_verdict": t[k]["verdict"],
                 "source": "Data source: Google Trends (https://www.google.com/trends); Kazakhstan, weekly, "
                           "exported 2026-11-27"}
                for k in trends.PAIRS for s in ("ru", "lat")]
        pd.DataFrame(rows).to_csv(CLEAN / "derived_h1_capture.csv", index=False)
        res["h1"] = {"verdict": t["h1_verdict"], "brands": {k: t[k] for k in trends.PAIRS}}
        # Robustness check: local brand spellings (rule committed 33cba59 before export; cannot upgrade verdicts)
        rb = trends.run_robustness()
        rb_rows = [{"brand": trends.PAIRS[k], **{c: v for c, v in r.items() if c != "terms"},
                    "terms": " | ".join(r["terms"]),
                    "source": "Data source: Google Trends (https://www.google.com/trends); Kazakhstan, weekly, "
                              "exported 2026-12-03"} for k, r in rb.items()]
        pd.DataFrame(rb_rows).to_csv(CLEAN / "derived_h1_robustness.csv", index=False)
        res["h1"]["robustness_local_spellings"] = rb
    else:
        res["h1"] = {"verdict": "not testable with available data",
                     "reason": "Google Trends exports missing (see data_gaps.md G10)"}

    # ---- H3 ----
    share = st[st.indicator == "ecom_share_of_retail"].set_index("year").value
    share_change = share[2025] - share[2022]
    pwc_mkt = man.loc["PWC_MKT_AOV_KZT_6M2025", "value"] / man.loc["PWC_MKT_AOV_KZT_6M2024", "value"] - 1
    pwc_all = man.loc["PWC_AOV_KZT_6M2025", "value"] / man.loc["PWC_AOV_KZT_6M2024", "value"] - 1
    kaspi = implied_value_per_purchase_change(man.loc["KSPI_ECOM_GMV_GROWTH_2025", "value"] / 100,
                                              man.loc["KSPI_ECOM_PURCH_GROWTH_2025", "value"] / 100)
    res["h3"] = {"ecom_share_2022": share[2022], "ecom_share_2025": share[2025],
                 "share_change_pp": share_change, "pwc_marketplace_aov_change_h1_2025": pwc_mkt,
                 "pwc_all_aov_change_h1_2025": pwc_all, "kaspi_value_per_purchase_change_2025": kaspi,
                 "verdict": h3_verdict(share_change, [pwc_mkt, kaspi])}

    # ---- macro context (World Bank) ----
    def wbv(c, i, y):
        s = wb[(wb.country == c) & (wb.indicator == i) & (wb.year == y)].value
        return float(s.iloc[0]) if len(s) else None
    res["macro"] = {c: {"gdp_pc_usd_latest": max(((y, wbv(c, "NY.GDP.PCAP.CD", y)) for y in range(2015, 2026)
                                                  if wbv(c, "NY.GDP.PCAP.CD", y)), default=None),
                        "pop_latest": max(((y, wbv(c, "SP.POP.TOTL", y)) for y in range(2015, 2026)
                                           if wbv(c, "SP.POP.TOTL", y)), default=None)}
                    for c in ("KAZ", "UZB", "KGZ")}
    res["kzt_per_usd"] = {y: wbv("KAZ", "PA.NUS.FCRF", y) for y in (2021, 2022, 2023, 2024, 2025)}

    OUT.mkdir(exist_ok=True)
    (OUT / "analysis_results.json").write_text(json.dumps(res, indent=2, default=float))
    return res


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, default=float))
