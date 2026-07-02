from __future__ import annotations

import math

from scipy.stats import norm


def analytic_greeks(option_type: str, S: float, K: float, T: float, r: float, q: float, sigma: float) -> dict[str, float]:
    if T <= 0.0:
        raise ValueError("Time to expiry must be positive")
    if sigma <= 0.0:
        raise ValueError("Volatility must be positive")
    if S <= 0.0 or K <= 0.0:
        raise ValueError("Spot and strike must be positive")

    sqrt_t = math.sqrt(T)
    d1 = (math.log(S / K) + (r - q + 0.5 * sigma * sigma) * T) / (sigma * sqrt_t)
    d2 = d1 - sigma * sqrt_t
    nd1 = norm.cdf(d1)
    nd2 = norm.cdf(d2)
    nprime_d1 = math.exp(-0.5 * d1 * d1) / math.sqrt(2 * math.pi)

    if option_type == "call":
        delta = math.exp(-q * T) * nd1
        gamma = math.exp(-q * T) * nprime_d1 / (S * sigma * sqrt_t)
        vega = S * math.exp(-q * T) * nprime_d1 * sqrt_t
        theta = -(S * math.exp(-q * T) * nprime_d1 * sigma / (2 * sqrt_t)) - r * K * math.exp(-r * T) * nd2 + q * S * math.exp(-q * T) * nd1
        rho = K * T * math.exp(-r * T) * nd2
    elif option_type == "put":
        delta = math.exp(-q * T) * (nd1 - 1.0)
        gamma = math.exp(-q * T) * nprime_d1 / (S * sigma * sqrt_t)
        vega = S * math.exp(-q * T) * nprime_d1 * sqrt_t
        theta = -(S * math.exp(-q * T) * nprime_d1 * sigma / (2 * sqrt_t)) + r * K * math.exp(-r * T) * (1.0 - nd2) - q * S * math.exp(-q * T) * (1.0 - nd1)
        rho = -K * T * math.exp(-r * T) * (1.0 - nd2)
    else:
        raise ValueError("option_type must be 'call' or 'put'")

    return {"delta": float(delta), "gamma": float(gamma), "vega": float(vega), "theta": float(theta), "rho": float(rho)}
