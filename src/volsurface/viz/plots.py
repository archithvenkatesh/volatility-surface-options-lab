from __future__ import annotations

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


def plot_smile(frame: pd.DataFrame) -> go.Figure:
    return px.line(frame, x="strike", y="implied_volatility", color="expiry_years", markers=True)


def plot_surface(frame: pd.DataFrame) -> go.Figure:
    fig = go.Figure(data=[go.Surface(z=frame.pivot(index="strike", columns="expiry_years", values="implied_volatility").values, x=frame["expiry_years"].unique(), y=frame["strike"].unique())])
    fig.update_layout(scene=dict(xaxis_title="Expiry", yaxis_title="Strike", zaxis_title="IV"))
    return fig


def plot_heatmap(frame: pd.DataFrame) -> go.Figure:
    pivot = frame.pivot(index="strike", columns="expiry_years", values="implied_volatility")
    return px.imshow(pivot)
