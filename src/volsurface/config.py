from dataclasses import dataclass


@dataclass(frozen=True)
class PricingConfig:
    spot: float = 100.0
    strike: float = 100.0
    expiry_years: float = 1.0
    rate: float = 0.05
    dividend: float = 0.01
    volatility: float = 0.2
