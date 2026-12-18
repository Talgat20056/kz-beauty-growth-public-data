"""Gate 4: first generated 7-slide draft -> outputs/deck/kz_beauty_growth_summary.pptx (git-ignored;
superseded by the hand-redesigned outputs/deck/kz_beauty_growth_summary_v2.pptx)

Same storyline as outputs/findings.md. Charts are the PNGs from src/charts.py.
Run:  .venv/bin/python -m src.deck
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
CHARTS, OUT = ROOT / "outputs" / "charts", ROOT / "outputs" / "deck"

PLUM, ROSE, INK, INK2, PAPER, WHITE = "3B1F3A", "C9A0B8", "1A1A1A", "55525A", "F7F4F6", "FFFFFF"
VERDICT_COLOR = {"Confirmed": "2E7D4F", "Killed": "B03A3A", "Not testable yet": "6B6870",
                 "Partially confirmed": "B7791F"}
HEAD, BODY = "Cambria", "Calibri"
DISCLAIMER = ("Independent student analysis using public data. Not affiliated with or endorsed by L'Oréal, "
              "Kaspi.kz, PwC, BusinesStat or any retailer. Not investment advice.")


def rgb(h: str) -> RGBColor:
    return RGBColor.from_string(h)


def text(slide, x, y, w, h, runs, size=14, color=INK, bold=False, font=BODY, align=PP_ALIGN.LEFT, name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    paras = runs if isinstance(runs, list) else [runs]
    for i, p_txt in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(6)
        r = p.add_run()
        r.text = p_txt
        r.font.size, r.font.bold, r.font.name = Pt(size), bold, font
        r.font.color.rgb = rgb(color)
    return tb


def bg(slide, color):
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = rgb(color)


def footer(slide, n, dark=False):
    c = ROSE if dark else INK2
    text(slide, 0.5, 7.05, 10.5, 0.3, DISCLAIMER, size=9, color=c, name="Footer disclaimer")
    text(slide, 12.3, 7.05, 0.6, 0.3, str(n), size=9, color=c, align=PP_ALIGN.RIGHT, name="Slide number")


def pill(slide, x, y, label):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(2.6), Inches(0.42))
    s.name = f"Verdict {label}"
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(VERDICT_COLOR[label])
    s.line.fill.background()
    tf = s.text_frame
    tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label.upper()
    r.font.size, r.font.bold, r.font.name = Pt(12), True, BODY
    r.font.color.rgb = rgb(WHITE)


def title(slide, t, dark=False):
    text(slide, 0.5, 0.4, 12.3, 1.0, t, size=28, bold=True, font=HEAD, color=WHITE if dark else PLUM,
         name="Title")


def finding_slide(prs, n, ttl, verdict, hyp, bullets, chart, source):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s, WHITE)
    title(s, ttl)
    pill(s, 0.5, 1.45, verdict)
    text(s, 3.3, 1.5, 4.1, 0.4, hyp, size=13, color=INK2, name="Hypothesis label")
    text(s, 0.5, 2.15, 4.9, 4.5, bullets, size=14, color=INK, name="Commentary")
    s.shapes.add_picture(str(CHARTS / chart), Inches(5.6), Inches(1.45), width=Inches(7.2))
    text(s, 5.6, 5.75, 7.2, 0.6, source, size=10,
         color=INK2, name="Source note")
    footer(s, n)
    return s


def build() -> Path:
    res = json.loads((ROOT / "outputs" / "analysis_results.json").read_text())
    h2, h3 = res["h2"]["change_pp"], res["h3"]
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    cp = prs.core_properties
    cp.author = cp.last_modified_by = "Talgat20056"
    cp.title = "Mass-market beauty growth in Kazakhstan, 2027-2028"
    cp.created = cp.modified = datetime(2026, 11, 27)

    # 1 title
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s, PLUM)
    text(s, 0.8, 2.0, 11.5, 1.6, "Where can mass-market beauty grow in Kazakhstan in 2027–2028?", size=40,
         bold=True, font=HEAD, color=WHITE, name="Title")
    text(s, 0.8, 3.9, 11.5, 0.9, "Brand, category, channel and price tier for L'Oréal's four global "
         "Consumer Products brands: a public-data analysis", size=18, color=ROSE, name="Subtitle")
    text(s, 0.8, 5.2, 11.5, 0.4, "Data as of 27 November 2026; H1 robustness check 3 December 2026", size=14, color=WHITE, name="Date")
    footer(s, 1, dark=True)

    # 2 executive summary
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s, WHITE)
    title(s, "Win marketplaces, hold price, re-energise Garnier")
    cards = [
        ("Channel", "Confirmed", f"Online share of retail +{h3['share_change_pp']:.1f} pts (2022–25); marketplace "
         "check −6%; Kaspi value per purchase ≈ −37%", "Make replenishment products easy to re-buy on marketplaces"),
        ("Price tier", "Killed", f"Low-price import origins lost {abs(h2['3304']):.1f} pts (beauty & skin) and "
         f"{abs(h2['3305']):.1f} pts (hair) of share", "Don't use price cuts as the growth lever"),
        ("Brand × category", "Partially confirmed", "Search share vs own category, 2022–25: Garnier −40% "
         "(−54% incl. Cyrillic spellings), NYX −55% (spelling check not possible)",
         "Re-energise Garnier micellar; validate NYX lip"),
    ]
    for i, (head, verdict, num, act) in enumerate(cards):
        x = 0.5 + i * 4.2
        card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.6), Inches(3.9), Inches(5.0))
        card.name = f"Card {head}"
        card.fill.solid()
        card.fill.fore_color.rgb = rgb(PAPER)
        card.line.fill.background()
        card.adjustments[0] = 0.05
        text(s, x + 0.3, 1.85, 3.3, 0.5, head, size=20, bold=True, font=HEAD, color=PLUM)
        pill(s, x + 0.3, 2.45, verdict)
        text(s, x + 0.3, 3.1, 3.3, 1.9, num, size=14, color=INK)
        text(s, x + 0.3, 5.0, 3.3, 1.4, "→ " + act, size=14, bold=True, color=PLUM)
    footer(s, 2)

    # 3-5 findings
    finding_slide(prs, 3, "Online is becoming an everyday, small-basket channel", "Confirmed",
                  "H3 · Channel",
                  [f"Online share of retail: {h3['ecom_share_2022']:.1f}% → {h3['ecom_share_2025']:.1f}% "
                   "(2022–25) [data]",
                   "Marketplaces hold 92% of e-commerce value; their average check fell 6% (H1 2024→H1 2025) [data]",
                   "Kaspi 2025: purchases +83% vs GMV +16% → value per purchase ≈ −37% [calc]",
                   "So what: growth comes from frequency, the pattern of replenishment goods (beauty link inferred)"],
                  "h3_ecom_share.png",
                  "Sources: stat.gov.kz (published 25 May 2026); PwC/Strategy& 6M2025 p. 11–13; Kaspi.kz "
                  "20-F FY2025 p. 93, 106")
    finding_slide(prs, 4, "No sign that Kazakhstan's beauty demand is trading down", "Killed",
                  "H2 · Price tier",
                  [f"Import share from below-median US$/kg origins: {abs(h2['3304']):.1f} pts lower in beauty & "
                   f"skin care, {abs(h2['3305']):.1f} pts lower in hair (2019–21 → 2023–25) [calc]",
                   "Holds under all 3 alternative definitions, incl. excluding Russia [calc]",
                   "Not proof of trading up: post-2022 supply rerouting can shift origins",
                   "So what: avoid price cuts; test smaller packs rather than lower price per ml"],
                  "h2_lower_tier_share.png",
                  "Source: UN Comtrade public API, Kazakhstan imports (CIF US$), retrieved 27 Nov 2026; shares [calc]")
    finding_slide(prs, 5, "Garnier is losing search ground in micellar water", "Partially confirmed",
                  "H1 · Brand × category",
                  ["Brand ÷ category search, 2022→25: Garnier vs micellar water −39.6%; NYX vs lipstick "
                   "−54.6% [calc]",
                   "With Cyrillic spellings added, Garnier still falls −54.0%: not a spelling artefact [calc]",
                   "NYX: spelling check not possible («Никс» = a streamer and the Knicks). Maybelline: +34.7% "
                   "(killed), but not robust",
                   "Partial, not confirmed: only the Russian-term pairs passed the zero-week rule"],
                  "h1_capture_ratio.png",
                  "Data source: Google Trends (https://www.google.com/trends), Kazakhstan, weekly, exported "
                  "27 Nov and 3 Dec 2026; UN Comtrade (context)")

    # 6 limits
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s, WHITE)
    title(s, "What public data cannot tell us yet")
    rows = [("Brand sales and shares in Kazakhstan", "Not published by any public source"),
            ("Product-level prices, packs and reviews", "Not collected, by design (author's decision)"),
            ("Beauty's share of e-commerce", "No public category split (PwC, Kaspi 20-F checked)"),
            ("Retail price tiers", "Import US$/kg is only a rough proxy"),
            ("NYX spelling check; L'Oréal Paris (H1)", "«Никс» means other things; L'Oréal Paris exploratory")]
    for i, (a, b) in enumerate(rows):
        y = 1.6 + i * 1.0
        box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(y), Inches(12.3), Inches(0.8))
        box.name = f"Limit {i+1}"
        box.fill.solid()
        box.fill.fore_color.rgb = rgb(PAPER)
        box.line.fill.background()
        text(s, 0.8, y + 0.22, 5.6, 0.4, a, size=16, bold=True, color=PLUM)
        text(s, 6.6, y + 0.22, 6.0, 0.4, b, size=15, color=INK)
    footer(s, 6)

    # 7 next steps
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s, PLUM)
    title(s, "Next steps to close the open questions", dark=True)
    steps = ["1   Validate Garnier micellar and NYX lip with marketplace search and sales data",
             "2   Validate the beauty link to online with marketplace category data",
             "3   Test smaller packs vs lower prices in a controlled marketplace pilot",
             "4   Refresh with the 12M2025 PwC report and 2026 Comtrade data when published"]
    text(s, 0.8, 1.9, 11.7, 4.5, steps, size=20, color=WHITE, name="Next steps")
    footer(s, 7, dark=True)

    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "kz_beauty_growth_summary.pptx"
    prs.save(path)
    return path


if __name__ == "__main__":
    print(build())
