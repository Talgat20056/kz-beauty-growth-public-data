"""Gate 2: validation checks -> docs/validation_report.md

Run:  .venv/bin/python -m src.validate
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INTERIM, CLEAN = ROOT / "data" / "interim", ROOT / "data" / "clean"


def partner_sum_gap(hs4: pd.DataFrame) -> pd.DataFrame:
    """Compare sum of partner rows with the reported World (partner 0) total, per HS code and year."""
    world = hs4[hs4.partner_code == 0].set_index(["hs", "year"])["value_usd"]
    parts = hs4[hs4.partner_code != 0].groupby(["hs", "year"])["value_usd"].sum()
    out = pd.DataFrame({"world_usd": world, "partner_sum_usd": parts})
    out["gap_pct"] = (out.partner_sum_usd / out.world_usd - 1) * 100
    return out.reset_index()


def main() -> None:
    hs4 = pd.read_csv(INTERIM / "comtrade_hs4_partner.csv")
    hs6 = pd.read_csv(INTERIM / "comtrade_hs6_world.csv")
    wb = pd.read_csv(CLEAN / "worldbank.csv")
    st = pd.read_csv(CLEAN / "statkz_ecommerce.csv")
    man = pd.read_csv(CLEAN / "manual_figures.csv")

    lines = [f"# Gate 2 validation report\n\nGenerated {date.today().isoformat()} by `src/validate.py`.\n"]

    # Comtrade
    p = hs4[hs4.partner_code != 0]
    gap = partner_sum_gap(hs4)
    lines += ["## UN Comtrade (Kazakhstan imports, HS 3304 / 3305)\n",
              f"- Partner-level rows: {len(p)} ({p.year.min()}–{p.year.max()}); partners per HS-year: "
              f"{p.groupby(['hs','year']).size().min()}–{p.groupby(['hs','year']).size().max()}",
              f"- Missing value: {p.value_usd.isna().sum()}; missing/zero net weight: "
              f"{(p.net_kg.fillna(0) <= 0).sum()}; weight flagged as estimated: {int(p.kg_estimated.sum())}",
              f"- Partner sum vs World total: max abs gap {gap.gap_pct.abs().max():.2f}% "
              "(should be ~0; confirms no partner rows were lost)",
              f"- HS6 world rows: {len(hs6)} (9 subheadings × {hs6.year.nunique()} years expected = "
              f"{9 * hs6.year.nunique()})",
              f"- `isReported` flag false on all rows: {bool((~hs4.is_reported.astype(bool)).all())} "
              "(Comtrade marks standardised data this way; values are still Kazakhstan's own reports)\n",
              "| HS | year | World US$ m | partner sum US$ m | gap % |", "|---|---|---|---|---|"]
    for r in gap.itertuples():
        lines.append(f"| {r.hs} | {r.year} | {r.world_usd/1e6:.1f} | {r.partner_sum_usd/1e6:.1f} | {r.gap_pct:.2f} |")
    uv = p.groupby("hs").unit_value_usd_kg.describe(percentiles=[.05, .5, .95])
    lines += ["\nUnit value (US$/kg) distribution across partner-years (sanity range):\n",
              uv.round(1).to_markdown(), ""]

    # World Bank
    cov = wb.groupby(["country", "indicator"]).year.agg(["min", "max", "count"]).reset_index()
    lines += ["## World Bank WDI\n", f"- Rows: {len(wb)}\n", cov.to_markdown(index=False), ""]

    # stat.gov.kz
    share = st[st.indicator == "ecom_share_of_retail"].set_index("year").value
    ok = abs(share.get(2025, float("nan")) - 14.3) < 1e-9 and abs(share.get(2024, float("nan")) - 14.1) < 1e-9
    lines += ["## stat.gov.kz e-commerce\n", f"- Rows: {len(st)}; missing values: {st.value.isna().sum()}",
              f"- 2024 = 14.1% and 2025 = 14.3% match the publication text: {ok}",
              "- Method break: 2021 excludes marketplaces (flag `includes_marketplaces`)\n"]

    # manual figures
    lines += ["## Hand-entered figures (`data/clean/manual_figures.csv`)\n",
              f"- Rows: {len(man)}; every row has url + location + as_of + tag: "
              f"{bool(man[['url','location','as_of','tag']].notna().all().all())}",
              f"- Cross-check PwC: 162.2/86.7 − 1 = {162.2/86.7-1:.0%} transactions growth (PDF says +87%); "
              f"21.2/27.9 − 1 = {21.2/27.9-1:.0%} average check (PDF says −24%)", ""]

    lines += ["## Not acquired\n",
              "- **Google Trends**: not collected. The approved method is a manual export from the web UI by the "
              "project owner; automated access is ruled out (robots.txt / Google ToS). H1 is therefore not "
              "testable in this run (see `data_gaps.md` G10).",
              "- **stat.gov.kz CPI for personal-care goods, population by region**: not acquired in this run "
              "(no working file link verified). H2's optional second test is skipped.\n"]
    (ROOT / "docs" / "validation_report.md").write_text("\n".join(lines))
    print("\n".join(lines[:12]))


if __name__ == "__main__":
    main()
