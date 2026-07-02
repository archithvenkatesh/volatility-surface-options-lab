from __future__ import annotations

from typing import Any

import pandas as pd


def scenario_table(spot: float, vol: float, rate: float, time_horizon_days: int = 30) -> pd.DataFrame:
    rows = []
    for spot_shock in [-0.2, -0.1, 0.0, 0.1, 0.2]:
        for vol_shock in [-0.1, 0.0, 0.1]:
            rows.append(
                {
                    "spot_shock": spot_shock,
                    "vol_shock": vol_shock,
                    "spot_level": spot * (1.0 + spot_shock),
                    "vol_level": max(vol + vol_shock, 0.01),
                    "rate": rate,
                    "time_horizon_days": time_horizon_days,
                }
            )
    return pd.DataFrame(rows)
