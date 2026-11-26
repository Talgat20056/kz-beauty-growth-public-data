import math

import pandas as pd

from src.clean import clean_statkz_ecom, to_number, unit_value
from src.validate import partner_sum_gap


def test_to_number_handles_statkz_formats():
    assert to_number("2 439 821,5") == 2439821.5
    assert to_number("12,5") == 12.5
    assert to_number(3.6) == 3.6
    assert to_number("2022*") == 2022
    assert math.isnan(to_number("n/a"))
    assert math.isnan(to_number(None))


def test_unit_value_never_divides_by_zero():
    uv = unit_value(pd.Series([100.0, 50.0, 10.0]), pd.Series([10.0, 0.0, None]))
    assert uv.iloc[0] == 10.0
    assert math.isnan(uv.iloc[1]) and math.isnan(uv.iloc[2])


def test_partner_sum_gap_zero_when_partners_add_up():
    df = pd.DataFrame({"hs": ["3304"] * 3, "year": [2025] * 3, "partner_code": [0, 643, 251],
                       "value_usd": [100.0, 60.0, 40.0]})
    gap = partner_sum_gap(df)
    assert abs(gap.gap_pct.iloc[0]) < 1e-12


def test_clean_statkz_ecom_parses_table(tmp_path):
    rows = [[None] * 6, ["title", None, None, None, None, None],
            [None, 2021, "2022*", "2023*", "2024*", "2025*"],
            ["Объем электронной коммерции (розничная торговля), млн.тенге", 1, 2, "2 439 821,5", 4, 5],
            ["Доля электронной торговли в общем объеме розничной торговли, %", 3.6, 12.5, 12.7, 14.1, 14.3]]
    p = tmp_path / "t.xlsx"
    pd.DataFrame(rows).to_excel(p, header=False, index=False)
    out = clean_statkz_ecom(p)
    share = out[out.indicator == "ecom_share_of_retail"].set_index("year").value
    assert share[2025] == 14.3 and share[2021] == 3.6
    vol = out[out.indicator == "ecom_retail_value"].set_index("year").value
    assert vol[2023] == 2439821.5
    assert out.loc[out.year == 2021, "includes_marketplaces"].eq(False).all()
