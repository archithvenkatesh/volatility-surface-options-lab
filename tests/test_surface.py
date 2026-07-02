from volsurface.calibration.surface import interpolate_surface
from volsurface.risk.portfolio import PortfolioPosition, aggregate_greeks


def test_surface_interpolation_returns_valid_values() -> None:
    strikes = [90.0, 100.0, 110.0]
    expiries = [0.25, 0.5, 1.0]
    iv_surface = {
        (strike, expiry): 0.2 + 0.01 * (strike / 100.0 - 1.0) + 0.02 * expiry
        for strike in strikes
        for expiry in expiries
    }

    value = interpolate_surface(iv_surface, 102.0, 0.75)
    assert value > 0.0


def test_portfolio_aggregation_works() -> None:
    positions = [
        PortfolioPosition(option_type="call", strike=100.0, expiry_years=0.5, quantity=2.0, spot=100.0, rate=0.05, dividend=0.0, volatility=0.2),
        PortfolioPosition(option_type="put", strike=100.0, expiry_years=0.5, quantity=-1.0, spot=100.0, rate=0.05, dividend=0.0, volatility=0.2),
    ]

    aggregated = aggregate_greeks(positions)
    assert aggregated["delta"] != 0.0
    assert aggregated["vega"] != 0.0
