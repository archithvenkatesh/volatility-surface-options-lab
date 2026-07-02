from __future__ import annotations

import math
from typing import Any

from scipy.optimize import brentq

from volsurface.models.black_scholes import bs_price


def implied_volatility(
    option_type: str,
    S: float,
    K: float,
    T: float,
    r: float,
    q: float,
    market_price: float,
    *,
    max_iter: int = 100,
    tol: float = 1e-8,
) -> dict[str, Any] | None:
    if market_price <= 0.0:
        return None

    def objective(sigma: float) -> float:
        return bs_price(option_type, S, K, T, r, q, sigma) - market_price

    try:
        sigma = brentq(objective, 1e-6, 2.0, maxiter=max_iter, xtol=tol)
        return {
            "implied_volatility": float(sigma),
            "solver": "brentq",
            "converged": True,
            "pricing_error": float(objective(sigma)),
        }
    except ValueError:
        return {"implied_volatility": None, "solver": "brentq", "converged": False, "pricing_error": None}
