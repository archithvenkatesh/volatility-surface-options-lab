from __future__ import annotations

import numpy as np


def pnl_grid(spot_grid: list[float], vol_grid: list[float], base_pnl: float) -> np.ndarray:
    return np.array([[base_pnl + s * 0.1 + v * 0.05 for v in vol_grid] for s in spot_grid], dtype=float)


def scenario_var(returns: list[float], confidence: float = 0.95) -> float:
    arr = np.array(returns, dtype=float)
    return float(np.percentile(arr, 100 * (1 - confidence)))
