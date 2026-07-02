from volsurface.models.binomial_tree import binomial_tree_price
from volsurface.models.black_scholes import bs_price


def test_european_binomial_converges_toward_black_scholes() -> None:
    params = dict(S=100.0, K=100.0, T=1.0, r=0.05, q=0.01, sigma=0.2)
    bs_price_value = bs_price("call", **params)
    tree_price = binomial_tree_price(option_type="call", steps=500, american=False, **params)

    assert abs(tree_price - bs_price_value) < 0.05
