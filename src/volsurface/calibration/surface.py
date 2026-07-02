from __future__ import annotations

import math
from typing import Any

import numpy as np
from scipy.interpolate import griddata


def interpolate_surface(surface: dict[tuple[float, float], float], strike: float, expiry: float) -> float:
    points = np.array(list(surface.keys()), dtype=float)
    values = np.array(list(surface.values()), dtype=float)
    if len(points) == 0:
        raise ValueError("surface cannot be empty")
    if len(points) == 1:
        return float(values[0])
    return float(griddata(points, values, (strike, expiry), method="linear"))


def build_surface(frame: Any) -> dict[tuple[float, float], float]:
    return {
        (row["strike"], row["expiry_years"]): row["implied_volatility"]
        for _, row in frame.iterrows()
    }
