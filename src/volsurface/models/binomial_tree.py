from __future__ import annotations

import math


def binomial_tree_price(
    option_type: str,
    S: float,
    K: float,
    T: float,
    r: float,
    q: float,
    sigma: float,
    steps: int = 100,
    american: bool = False,
) -> float:
    if steps <= 0:
        raise ValueError("steps must be positive")
    dt = T / steps
    u = math.exp(sigma * math.sqrt(dt))
    d = 1.0 / u
    disc = math.exp(-r * dt)
    p = (math.exp((r - q) * dt) - d) / (u - d)
    p = min(max(p, 0.0), 1.0)

    stock_prices = [S * (u ** i) * (d ** (steps - i)) for i in range(steps + 1)]

    if option_type == "call":
        payoff = [max(s - K, 0.0) for s in stock_prices]
    elif option_type == "put":
        payoff = [max(K - s, 0.0) for s in stock_prices]
    else:
        raise ValueError("option_type must be 'call' or 'put'")

    for i in range(steps - 1, -1, -1):
        values = []
        for j in range(i + 1):
            value = disc * (p * payoff[j + 1] + (1 - p) * payoff[j])
            if american:
                stock = S * (u ** j) * (d ** (i - j))
                if option_type == "call":
                    value = max(value, max(stock - K, 0.0))
                else:
                    value = max(value, max(K - stock, 0.0))
            values.append(value)
        payoff = values

    return float(payoff[0])
