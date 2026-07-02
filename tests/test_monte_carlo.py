import numpy as np

from volsurface.models.black_scholes import bs_price
from volsurface.models.monte_carlo import monte_carlo_price


def test_monte_carlo_price_is_close_to_black_scholes_within_ci() -> None:
    params = dict(S=100.0, K=100.0, T=1.0, r=0.05, q=0.01, sigma=0.2)
    bs_value = bs_price("call", **params)
    result = monte_carlo_price(option_type="call", paths=6000, seed=42, antithetic=True, **params)

    assert abs(result["price"] - bs_value) < 2 * result["standard_error"] + 0.05
