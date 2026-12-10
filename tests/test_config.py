from nc_value_radar.config import Settings


def test_default_liquidity_threshold_is_positive() -> None:
    assert Settings().min_daily_turnover_pln > 0
