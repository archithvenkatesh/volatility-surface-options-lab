from __future__ import annotations

import math
from typing import Literal

import numpy as np
from scipy.stats import norm

OptionType = Literal["call", "put"]


def _validate_inputs(S: float, K: float, T: float, r: float, q: float, sigma: float) -> None:
    if S <= 0.0 or K <= 0.0:
        raise ValueError("Spot and strike must be positive")
    if T <= 0.0:
        raise ValueError("Time to expiry must be positive")
    if sigma < 0.0:
        raise ValueError("Volatility must be non-negative")


def _d1_d2(S: float, K: float, T: float, r: float, q: float, sigma: float) -> tuple[float, float]:
    _validate_inputs(S, K, T, r, q, sigma)
    if sigma <= 1e-12 or T <= 1e-12:
        forward = S * math.exp((r - q) * T)
        if forward <= K:
            return float("-inf"), float("-inf")
        return float("inf"), float("inf")
    sqrt_t = math.sqrt(T)
    d1 = (math.log(S / K) + (r - q + 0.5 * sigma * sigma) * T) / (sigma * sqrt_t)
    d2 = d1 - sigma * sqrt_t
    return d1, d2


def bs_price(
    option_type: OptionType,
    S: float,
    K: float,
    T: float,
    r: float,
    q: float,
    sigma: float,
) -> float:
    d1, d2 = _d1_d2(S, K, T, r, q, sigma)
    if math.isinf(d1) and math.isinf(d2):
        if option_type == "call":
            return max(S * math.exp(-q * T) - K * math.exp(-r * T), 0.0)
        return max(K * math.exp(-r * T) - S * math.exp(-q * T), 0.0)
    if option_type == "call":
        return float(S * math.exp(-q * T) * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2))
    if option_type == "put":
        return float(K * math.exp(-r * T) * norm.cdf(-d2) - S * math.exp(-q * T) * norm.cdf(-d1))
    raise ValueError("option_type must be 'call' or 'put'")


def put_call_parity(call: float, put: float, S: float, K: float, T: float, r: float, q: float) -> float:
    return call - put - (S * math.exp(-q * T) - K * math.exp(-r * T))
