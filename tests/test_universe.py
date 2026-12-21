from nc_value_radar.ingest.universe import get_universe


def test_tickers_are_unique() -> None:
    tickers = [c.ticker for c in get_universe()]
    assert len(tickers) == len(set(tickers))


def test_both_markets_present() -> None:
    assert {c.market for c in get_universe()} == {"GPW", "NC"}


def test_tickers_are_three_char_uppercase_gpw_codes() -> None:
    for c in get_universe():
        assert len(c.ticker) == 3, c
        assert c.ticker.isalnum(), c
        assert c.ticker == c.ticker.upper(), c
