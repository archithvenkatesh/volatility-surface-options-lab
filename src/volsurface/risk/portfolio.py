from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from volsurface.greeks.analytic import analytic_greeks
from volsurface.models.black_scholes import bs_price


@dataclass
class PortfolioPosition:
    option_type: str
    strike: float
    expiry_years: float
    quantity: float
    spot: float
    rate: float
    dividend: float
    volatility: float


def aggregate_greeks(positions: list[PortfolioPosition]) -> dict[str, float]:
    totals = {"delta": 0.0, "gamma": 0.0, "vega": 0.0, "theta": 0.0, "rho": 0.0}
    for position in positions:
        greeks = analytic_greeks(
            position.option_type,
            position.spot,
            position.strike,
            position.expiry_years,
            position.rate,
            position.dividend,
            position.volatility,
        )
        quantity = position.quantity
        for key in totals:
            totals[key] += greeks[key] * quantity
    return totals


def portfolio_value(positions: list[PortfolioPosition]) -> float:
    total = 0.0
    for position in positions:
        price = bs_price(
            position.option_type,
            position.spot,
            position.strike,
            position.expiry_years,
            position.rate,
            position.dividend,
            position.volatility,
        )
        total += price * position.quantity
    return total
