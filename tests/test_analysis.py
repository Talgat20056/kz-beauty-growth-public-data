import pandas as pd
import pytest

from src.analysis import (cagr, classify_tiers, h2_verdict, h3_verdict,
                          implied_value_per_purchase_change, tier_shares)


def test_cagr_doubles_over_one_year():
    assert cagr(100, 200, 1) == pytest.approx(1.0)
    assert cagr(149.1, 330.7, 4) == pytest.approx(0.2204, abs=1e-3)
    with pytest.raises(ValueError):
        cagr(0, 10, 2)


def test_implied_value_per_purchase_divides_growth_factors():
    assert implied_value_per_purchase_change(0.16, 0.83) == pytest.approx(-0.3661, abs=1e-4)
    assert implied_value_per_purchase_change(0.10, 0.10) == pytest.approx(0.0)


def _toy():
    # partner 1: cheap (US$2/kg), partner 2: expensive (US$20/kg), partner 3: appears only later
    rows = [(1, 2019, 100, 50), (2, 2019, 100, 5), (1, 2023, 100, 50), (2, 2023, 300, 15),
            (3, 2023, 100, 10)]
    return pd.DataFrame(rows, columns=["partner_code", "year", "value_usd", "net_kg"])


def test_classify_tiers_uses_base_period_median():
    t = classify_tiers(_toy(), base_years=(2019,))
    assert t[1] == "lower" and t[2] == "higher"
    assert 3 not in t.index  # no base-period imports -> unclassified


def test_tier_shares_include_unclassified_in_denominator():
    df = _toy()
    t = classify_tiers(df, base_years=(2019,))
    s = tier_shares(df, t, {"base": (2019,), "recent": (2023,)}).set_index(["period", "tier"]).share_pct
    assert s[("base", "lower")] == pytest.approx(50.0)
    assert s[("recent", "lower")] == pytest.approx(20.0)   # 100 / 500
    assert s[("recent", "unclassified")] == pytest.approx(20.0)


def test_h2_verdict_thresholds():
    assert h2_verdict({"3304": 6, "3305": 5}) == "confirmed"
    assert h2_verdict({"3304": 6, "3305": 1}) == "partially confirmed"
    assert h2_verdict({"3304": 6, "3305": -5}) == "killed"
    assert h2_verdict({"3304": -15.1, "3305": -9.2}) == "killed"


def test_h3_verdict_thresholds():
    assert h3_verdict(1.8, [-0.06, -0.37]) == "confirmed"
    assert h3_verdict(0.5, [-0.06, -0.37]) == "partially confirmed"
    assert h3_verdict(1.8, [-0.06, 0.02]) == "partially confirmed"
    assert h3_verdict(1.8, [0.06, 0.02]) == "killed"
