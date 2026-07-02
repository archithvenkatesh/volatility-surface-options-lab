import numpy as np

from volsurface.models.black_scholes import bs_price, put_call_parity


def test_put_call_parity() -> None:
    spot = 100.0
    strike = 100.0
    expiry = 1.0
    rate = 0.05
    dividend = 0.01
    sigma = 0.2

    call = bs_price("call", spot, strike, expiry, rate, dividend, sigma)
    put = bs_price("put", spot, strike, expiry, rate, dividend, sigma)

    parity = put_call_parity(call, put, spot, strike, expiry, rate, dividend)

    assert abs(parity) < 1e-10
