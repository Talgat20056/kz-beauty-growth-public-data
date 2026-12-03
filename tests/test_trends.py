import pandas as pd
import pytest

from src.trends import capture_ratio, h1_verdict, pair_result, pair_verdict, read_trends_csv

OLD_LAYOUT = """Category: All categories

Week,Garnier: (Kazakhstan),micellar water: (Kazakhstan)
2022-01-02,40,20
2022-01-09,<1,20
2025-01-05,20,40
2025-01-12,20,40
"""
NEW_LAYOUT = """Time,Garnier,micellar water
2022-01-02,40,20
2025-01-05,20,40
"""


def test_reads_both_export_layouts_and_treats_lt1_as_zero():
    old = read_trends_csv(OLD_LAYOUT)
    assert list(old.columns) == ["date", "brand", "category"]
    assert old.brand.iloc[1] == 0
    assert len(read_trends_csv(NEW_LAYOUT)) == 2


def test_capture_ratio_per_year():
    df = read_trends_csv(OLD_LAYOUT)
    assert capture_ratio(df, 2022) == pytest.approx(20 / 20)   # mean(40, 0) / mean(20, 20)
    assert capture_ratio(df, 2025) == pytest.approx(0.5)


def test_pair_result_and_verdicts():
    r = pair_result(read_trends_csv(OLD_LAYOUT))
    assert r["r_change"] == pytest.approx(-0.5)
    assert r["category_not_shrinking"] and r["usable"]
    assert pair_verdict(r, r) == "confirmed"
    assert pair_verdict(r, None) == "partial"          # holds for one spelling only
    flat = {**r, "r_change": -0.05}
    assert pair_verdict(flat, flat) == "killed"
    noisy = {**r, "usable": False}
    assert pair_verdict(noisy, noisy).startswith("not testable")
    assert h1_verdict({"a": "killed", "b": "partial"}) == "partially confirmed"
    assert h1_verdict({"a": "not testable (too many zero weeks)"}) == "not testable with available data"


# ---- Robustness check: local brand spellings (hypothesis_tree.md, drafted 2026-12-03) ----
from src.trends import read_trends_terms, robustness_outcome, robustness_result  # noqa: E402

THREE_TERMS = """Category: All categories

Week,Garnier: (Kazakhstan),Гарньер + Гарнье: (Kazakhstan),мицеллярная вода: (Kazakhstan)
2022-01-02,30,10,20
2022-01-09,30,10,20
2025-01-05,10,30,40
2025-01-12,10,<1,40
"""


def test_reads_three_term_export_with_cyrillic_header():
    df = read_trends_terms(THREE_TERMS, ["latin", "local", "category"])
    assert list(df.columns) == ["date", "latin", "local", "category"]
    assert df.local.iloc[3] == 0
    with pytest.raises(ValueError):
        read_trends_terms(THREE_TERMS, ["brand", "category"])     # wrong term count is refused


def test_robustness_result_combines_spellings():
    r = robustness_result(read_trends_terms(THREE_TERMS, ["latin", "local", "category"]))
    assert r["r_latin_change"] == pytest.approx((10 / 40) / (30 / 20) - 1)    # latin alone: -83%
    assert r["r_combined_2022"] == pytest.approx(40 / 20)
    assert r["r_combined_2025"] == pytest.approx(25 / 40)                    # mean(40, 10) / 40
    assert r["local_share_2022"] == pytest.approx(0.25)
    assert r["local_share_2025"] == pytest.approx(15 / 25)
    assert r["zero_share"] == 0 and r["usable"]                              # combined brand never 0


def _res(change, usable=True, cat_ok=True):
    return {"r_combined_change": change, "usable": usable, "category_not_shrinking": cat_ok}


def test_robustness_outcome_rules():
    assert robustness_outcome("partial", _res(-0.25)) == "holds"
    assert robustness_outcome("partial", _res(-0.25, cat_ok=False)) == "weakened"
    assert robustness_outcome("partial", _res(-0.15)) == "weakened"
    assert robustness_outcome("partial", _res(-0.05)) == "fails"
    assert robustness_outcome("partial", _res(0.30)) == "fails"
    assert robustness_outcome("killed", _res(0.30)) == "kill holds"
    assert robustness_outcome("killed", _res(-0.12)) == "conflicts"
    assert robustness_outcome("not testable (too many zero weeks)", _res(-0.5)) == "exploratory"
    assert robustness_outcome("partial", _res(-0.5, usable=False)) == "not testable"


def test_excluded_local_term_is_not_testable_and_keeps_only_latin_metrics():
    from src.trends import exclude_local
    r = exclude_local(robustness_result(read_trends_terms(THREE_TERMS, ["latin", "local", "category"])), "why")
    assert not any("local" in k or "combined" in k for k in r)
    assert "r_latin_change" in r
    assert robustness_outcome("partial", r) == "not testable (local term contaminated)"
