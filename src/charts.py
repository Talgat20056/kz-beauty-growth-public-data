"""Gate 3: charts with action titles and source footnotes -> outputs/charts/*.png

Palette: reference data-viz palette (categorical slots 1-3 and the blue/red diverging pair,
documented as validated for colour-vision deficiency). Values are direct-labelled on every
chart, so identity never relies on colour alone.

Run:  .venv/bin/python -m src.charts
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CLEAN, CHARTS = ROOT / "data" / "clean", ROOT / "outputs" / "charts"

BLUE, ORANGE, AQUA, RED = "#2a78d6", "#eb6834", "#1baf7a", "#e34948"
GREY, INK, INK2, GRID, SURFACE = "#b9b8b3", "#0b0b0b", "#52514e", "#e7e6e2", "#fcfcfb"
GROUP_COLOR = {"Makeup": BLUE, "Skin care": ORANGE, "Hair care": AQUA, "Nails": GREY}

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": SURFACE, "text.parse_math": False, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
})


def _frame(title: str, subtitle: str, source: str, size=(9, 5.2)):
    fig, ax = plt.subplots(figsize=size)
    fig.subplots_adjust(top=0.80, bottom=0.20, left=0.10, right=0.97)
    fig.text(0.02, 0.95, title, fontsize=13.5, fontweight="bold", color=INK, va="top")
    fig.text(0.02, 0.885, subtitle, fontsize=10, color=INK2, va="top")
    fig.text(0.02, 0.025, source, fontsize=7.5, color=INK2, va="bottom", wrap=True)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    return fig, ax


def _save(fig, name: str) -> None:
    CHARTS.mkdir(parents=True, exist_ok=True)
    fig.savefig(CHARTS / name, dpi=200, metadata={"Software": None})
    plt.close(fig)


def chart_ecom_share() -> None:
    st = pd.read_csv(CLEAN / "statkz_ecommerce.csv")
    s = st[st.indicator == "ecom_share_of_retail"].sort_values("year")
    fig, ax = _frame("Online's share of Kazakhstan retail rose 1.8 pts in 2022–25, to 14.3%",
                     "E-commerce share of total retail trade, % (2022 onward includes marketplaces)",
                     "Source: Bureau of National Statistics (stat.gov.kz), 'E-commerce in the Republic of Kazakhstan "
                     "(2025)', Table 1, published 25 May 2026. [data]\n2021 excludes marketplaces, so it is shown in "
                     "grey and is not comparable with later years.")
    colors = [GREY if y == 2021 else BLUE for y in s.year]
    bars = ax.bar(s.year.astype(str), s.value, color=colors, width=0.6)
    for b, v in zip(bars, s.value):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.3, f"{v:.1f}%", ha="center", color=INK, fontsize=10)
    ax.set_ylim(0, 17)
    ax.set_ylabel("% of retail trade")
    _save(fig, "h3_ecom_share.png")


def chart_aov() -> None:
    m = pd.read_csv(CLEAN / "manual_figures.csv").set_index("id").value
    fig, ax = _frame("Marketplace baskets are shrinking while online-store baskets grow",
                     "Average check, KZT thousand, H1 2024 vs H1 2025",
                     "Source: PwC Kazakhstan / Strategy&, 'Retail e-commerce market in the Republic of Kazakhstan, "
                     "6 months 2025' (RU PDF, p. 12). [data] Changes are [calc].")
    labels = ["Marketplaces\n(92% of e-commerce value)", "Online stores\n(8%)"]
    h1_24 = [m["PWC_MKT_AOV_KZT_6M2024"], m["PWC_SHOP_AOV_KZT_6M2024"]]
    h1_25 = [m["PWC_MKT_AOV_KZT_6M2025"], m["PWC_SHOP_AOV_KZT_6M2025"]]
    x = range(len(labels))
    b1 = ax.bar([i - 0.18 for i in x], h1_24, width=0.34, color=GREY, label="H1 2024")
    b2 = ax.bar([i + 0.18 for i in x], h1_25, width=0.34, color=BLUE, label="H1 2025")
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.5, f"{b.get_height():.1f}",
                    ha="center", color=INK)
    for i, (a, b) in enumerate(zip(h1_24, h1_25)):
        ax.text(i, max(a, b) + 4, f"{b / a - 1:+.0%}", ha="center", fontweight="bold", color=INK)
    ax.set_xticks(list(x), labels)
    ax.set_ylim(0, 46)
    ax.set_ylabel("KZT thousand")
    ax.legend(frameon=False, loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2)
    _save(fig, "h3_average_check.png")


def chart_kaspi() -> None:
    m = pd.read_csv(CLEAN / "manual_figures.csv").set_index("id").value
    fig, ax = _frame("On Kaspi, purchases grew 5× faster than sales value in 2025",
                     "Kaspi.kz e-Commerce, growth in 2025 vs 2024, %",
                     "Source: Kaspi.kz Form 20-F for FY2025 (filed 16 Mar 2026), PDF p. 93 and p. 106. [data] "
                     "Implied value per purchase = 1.16 / 1.83 − 1 ≈ −37% [calc];\npurchases include e-Grocery and "
                     "e-Cars, so the mix effect is not isolated.", size=(9, 4.6))
    vals = [m["KSPI_ECOM_GMV_GROWTH_2025"], m["KSPI_ECOM_PURCH_GROWTH_2025"]]
    bars = ax.barh(["e-Commerce GMV", "e-Commerce purchases"], vals, color=[GREY, BLUE], height=0.5)
    for b, v in zip(bars, vals):
        ax.text(v + 1.5, b.get_y() + b.get_height() / 2, f"+{v:.0f}%", va="center", color=INK, fontsize=11)
    ax.set_xlim(0, 100)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", color=GRID)
    fig.subplots_adjust(left=0.24)
    _save(fig, "h3_kaspi_purchases_vs_gmv.png")


def chart_h2_tiers() -> None:
    t = pd.read_csv(CLEAN / "derived_h2_tier_shares.csv", dtype={"hs": str})
    low = t[t.tier == "lower"].pivot(index="hs", columns="period", values="share_pct")
    fig, ax = _frame("No sign of trading down: low-price origins lost 9–15 pts of import share",
                     "Share of Kazakhstan's import value from origins with below-median US$/kg (2019–21 basis), %",
                     "Source: UN Comtrade public API, reporter Kazakhstan, imports (CIF US$), retrieved 27 Nov 2026. "
                     "Tiering and shares are [calc]; see data/clean/derived_h2_tier_shares.csv.\nUnit value is a proxy "
                     "for price level: origin ≠ brand, and post-2022 supply-chain rerouting can shift origins without "
                     "any change in consumer prices.")
    names = {"3304": "HS 3304\nBeauty, make-up & skin care", "3305": "HS 3305\nHair preparations"}
    x = range(len(low))
    b1 = ax.bar([i - 0.18 for i in x], low["2019-2021"], width=0.34, color=GREY, label="2019–2021")
    b2 = ax.bar([i + 0.18 for i in x], low["2023-2025"], width=0.34, color=BLUE, label="2023–2025")
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1, f"{b.get_height():.0f}%", ha="center", color=INK)
    for i, h in enumerate(low.index):
        d = low.loc[h, "2023-2025"] - low.loc[h, "2019-2021"]
        ax.text(i, 104, f"{d:+.1f} pts", ha="center", fontweight="bold", color=INK)
    ax.set_xticks(list(x), [names[h] for h in low.index])
    ax.set_ylim(0, 112)
    ax.set_ylabel("% of import value")
    ax.legend(frameon=False, loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2)
    _save(fig, "h2_lower_tier_share.png")


def chart_h2_origins() -> None:
    from src.analysis import BASE, RECENT  # local import keeps charts runnable on its own
    d = pd.read_csv(ROOT / "data" / "interim" / "comtrade_hs4_partner.csv", dtype={"hs": str})
    d = d[(d.partner_code != 0) & (d.hs == "3304")]

    def share(yrs):
        q = d[d.year.isin(yrs)]
        return q.groupby("partner").value_usd.sum() / q.value_usd.sum() * 100

    s = (share(RECENT) - share(BASE)).fillna(0).sort_values()
    s = pd.concat([s.head(4), s.tail(4)])
    s.index = [i.replace("Russian Federation", "Russia").replace("Rep. of Korea", "Korea") for i in s.index]
    fig, ax = _frame("France gained the most import share in beauty; Russia and China lost the most",
                     "HS 3304: change in share of import value, 2019–21 → 2023–25, percentage points",
                     "Source: UN Comtrade public API, reporter Kazakhstan, imports (CIF US$), retrieved 27 Nov 2026. "
                     "Changes are [calc] (aggregated shares only; raw extract not redistributed).", size=(9, 5.2))
    colors = [RED if v < 0 else BLUE for v in s.values]
    bars = ax.barh(s.index, s.values, color=colors, height=0.6)
    for b, v in zip(bars, s.values):
        ax.text(v + (0.3 if v >= 0 else -0.3), b.get_y() + b.get_height() / 2, f"{v:+.1f}",
                va="center", ha="left" if v >= 0 else "right", color=INK)
    ax.axvline(0, color=INK2, linewidth=0.8)
    ax.set_xlim(-13, 10)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", color=GRID)
    fig.subplots_adjust(left=0.18)
    _save(fig, "h2_origin_share_change.png")


def chart_categories() -> None:
    g = pd.read_csv(CLEAN / "derived_hs6_growth.csv", dtype={"hs6": str})
    g = g[g.value_2025_usd_m >= 10].sort_values("cagr_2021_2025_pct")  # drop sub-US$10m niches
    fig, ax = _frame("Makeup imports grew fastest in 2021–25, led by lip and eye products",
                     "Kazakhstan import value by HS subheading, CAGR 2021–2025 (US$), subheadings ≥ US$10m in 2025",
                     "Source: UN Comtrade public API, reporter Kazakhstan, imports (CIF US$), retrieved 27 Nov 2026. "
                     "CAGR is [calc]. Context for H1 only: imports ≠ retail sales,\nand US$ values include inflation. "
                     "Hair colour sits inside 'Other hair preparations' and cannot be isolated.", size=(9, 5.4))
    bars = ax.barh(g.label, g.cagr_2021_2025_pct, color=[GROUP_COLOR[x] for x in g.group], height=0.6)
    for b, v, a, z in zip(bars, g.cagr_2021_2025_pct, g.value_2021_usd_m, g.value_2025_usd_m):
        ax.text(v + 0.8, b.get_y() + b.get_height() / 2, f"{v:.1f}%/yr  (US${a:.0f}m → {z:.0f}m)",
                va="center", color=INK, fontsize=9)
    ax.set_xlim(0, 62)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", color=GRID)
    handles = [plt.Rectangle((0, 0), 1, 1, color=GROUP_COLOR[k]) for k in ("Makeup", "Skin care", "Hair care")]
    ax.legend(handles, ["Makeup", "Skin care", "Hair care"], frameon=False, loc="lower right")
    fig.subplots_adjust(left=0.30)
    _save(fig, "h1_context_category_growth.png")


def chart_h1_capture() -> None:
    f = CLEAN / "derived_h1_capture.csv"
    if not f.exists():
        return
    d = pd.read_csv(f)
    ru = d[d.spelling == "ru"].set_index("brand")
    order = ["Maybelline New York", "Garnier", "NYX Professional Makeup", "L'Oréal Paris"]
    cat = {"Garnier": "micellar water", "Maybelline New York": "mascara",
           "NYX Professional Makeup": "lipstick", "L'Oréal Paris": "hair dye"}
    fig, ax = _frame("Garnier and NYX lost search ground to their categories; Maybelline gained",
                     "Change in capture ratio R = brand ÷ category search interest, 2022 → 2025 "
                     "(Russian category terms, Kazakhstan)",
                     "Data source: Google Trends (https://www.google.com/trends), Kazakhstan, weekly, 2022–2025, "
                     "exported 27 Nov 2026. R and its change are [calc].\nBrand and category in the same request. "
                     "English-term pairs and L'Oréal Paris dropped under the pre-registered >30% zero-week rule.",
                     size=(9, 5.2))
    labels = [f"{b}\n(vs {cat[b]})" for b in order]
    vals = [ru.loc[b, "r_change"] * 100 if ru.loc[b, "usable"] else 0 for b in order]
    colors = [RED if v < 0 else BLUE for v in vals]
    bars = ax.barh(labels, vals, color=colors, height=0.55)
    for b, v, name in zip(bars, vals, order):
        y = b.get_y() + b.get_height() / 2
        if not ru.loc[name, "usable"]:
            ax.text(1, y, "not testable: brand ~0 in 99% of weeks", va="center", color=INK2, fontsize=9)
        else:
            ax.text(v + (1.5 if v >= 0 else -1.5), y, f"{v:+.0f}%", va="center",
                    ha="left" if v >= 0 else "right", color=INK, fontsize=11)
    for x in (-20, -10):
        ax.axvline(x, color=INK2, linewidth=0.8, linestyle=(0, (3, 3)))
    ax.text(-21, 3.45, "confirm ≤ −20%", ha="right", fontsize=8, color=INK2)
    ax.text(-9, 3.45, "partial ≤ −10%", ha="left", fontsize=8, color=INK2)
    ax.axvline(0, color=INK2, linewidth=0.8)
    ax.set_xlim(-70, 50)
    ax.set_ylim(-0.6, 3.7)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", color=GRID)
    fig.subplots_adjust(left=0.27)
    _save(fig, "h1_capture_ratio.png")


def main() -> None:
    for f in (chart_ecom_share, chart_aov, chart_kaspi, chart_h2_tiers, chart_h2_origins, chart_categories, chart_h1_capture):
        f()
    print("charts:", sorted(p.name for p in CHARTS.glob("*.png")))


if __name__ == "__main__":
    main()
