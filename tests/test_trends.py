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
