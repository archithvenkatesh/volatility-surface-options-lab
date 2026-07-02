from __future__ import annotations

import math
from typing import Any

import numpy as np
import pandas as pd


def generate_synthetic_chain(
    spot: float = 100.0,
    expiries: list[float] | None = None,
    strikes: list[float] | None = None,
    base_vol: float = 0.2,
    skew: float = 0.1,
    curvature: float = 0.05,
    noise: float = 0.01,
) -> pd.DataFrame:
    if expiries is None:
        expiries = [7.0 / 365.0, 14.0 / 365.0, 30.0 / 365.0, 60.0 / 365.0, 90.0 / 365.0, 180.0 / 365.0, 365.0 / 365.0]
    if strikes is None:
        strikes = [spot * x for x in [0.6, 0.7, 0.8, 0.9, 0.95, 1.0, 1.05, 1.1, 1.2, 1.4]]

    rows: list[dict[str, Any]] = []
    for expiry in expiries:
        for strike in strikes:
            moneyness = math.log(strike / spot)
            iv = base_vol + skew * moneyness + curvature * moneyness * moneyness + 0.01 * expiry * 2.0
            iv = max(iv, 0.05)
            iv += np.random.normal(0.0, noise)
            iv = max(iv, 0.05)
            bid = max(spot * 0.01, abs(spot - strike) * 0.01 + 0.5 * iv * spot * math.sqrt(expiry))
            ask = bid * 1.02 + 0.03
            mid = 0.5 * (bid + ask)
            rows.append(
                {
                    "expiry_years": expiry,
                    "strike": strike,
                    "spot": spot,
                    "implied_volatility": iv,
                    "bid": bid,
                    "ask": ask,
                    "mid_price": mid,
                    "volume": int(1000 + np.random.randint(0, 500)),
                    "open_interest": int(400 + np.random.randint(0, 300)),
                }
            )
    return pd.DataFrame(rows)
