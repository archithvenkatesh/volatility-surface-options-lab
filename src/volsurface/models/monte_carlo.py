from __future__ import annotations

import math
from typing import Any

import numpy as np


def monte_carlo_price(
    option_type: str,
    S: float,
    K: float,
    T: float,
    r: float,
    q: float,
    sigma: float,
    paths: int = 10000,
    seed: int | None = None,
    antithetic: bool = True,
) -> dict[str, Any]:
    if paths <= 0:
        raise ValueError("paths must be positive")
    rng = np.random.default_rng(seed)
    z = rng.standard_normal(paths // 2 if antithetic else paths)
    if antithetic:
        z = np.concatenate([z, -z])
    log_returns = (r - q - 0.5 * sigma * sigma) * T + sigma * math.sqrt(T) * z
    terminal = S * np.exp(log_returns)
    if option_type == "call":
        payoffs = np.maximum(terminal - K, 0.0)
    elif option_type == "put":
        payoffs = np.maximum(K - terminal, 0.0)
    else:
        raise ValueError("option_type must be 'call' or 'put'")
    discounted = np.exp(-r * T) * payoffs
    price = float(discounted.mean())
    std_error = float(discounted.std(ddof=1) / math.sqrt(len(discounted)))
    ci = (price - 1.96 * std_error, price + 1.96 * std_error)
    return {
        "price": price,
        "standard_error": std_error,
        "confidence_interval": ci,
        "paths": len(discounted),
    }
