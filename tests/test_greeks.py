from volsurface.greeks.analytic import analytic_greeks
from volsurface.greeks.finite_difference import finite_difference_greeks


def test_greeks_are_numerically_reasonable() -> None:
    params = dict(S=100.0, K=100.0, T=1.0, r=0.05, q=0.01, sigma=0.2)
    analytic = analytic_greeks("call", **params)
    finite = finite_difference_greeks("call", **params)

    assert analytic["delta"] > 0.0
    assert analytic["gamma"] > 0.0
    assert analytic["vega"] > 0.0
    assert abs(analytic["delta"] - finite["delta"]) < 0.05
    assert abs(analytic["gamma"] - finite["gamma"]) < 0.05
