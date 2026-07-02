from volsurface.calibration.implied_vol import implied_volatility
from volsurface.models.black_scholes import bs_price


def test_implied_volatility_solver_recovers_known_volatility() -> None:
    params = dict(S=100.0, K=100.0, T=1.0, r=0.05, q=0.01, sigma=0.2)
    market_price = bs_price("call", **params)

    result = implied_volatility("call", 100.0, 100.0, 1.0, 0.05, 0.01, market_price)

    assert result is not None
    assert abs(result["implied_volatility"] - 0.2) < 0.02
