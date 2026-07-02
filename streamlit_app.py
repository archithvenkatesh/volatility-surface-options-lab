from __future__ import annotations

import pandas as pd
import streamlit as st

from volsurface.calibration.implied_vol import implied_volatility
from volsurface.calibration.surface import build_surface
from volsurface.data.synthetic_chain import generate_synthetic_chain
from volsurface.greeks.analytic import analytic_greeks
from volsurface.greeks.finite_difference import finite_difference_greeks
from volsurface.models.binomial_tree import binomial_tree_price
from volsurface.models.black_scholes import bs_price
from volsurface.models.monte_carlo import monte_carlo_price
from volsurface.risk.metrics import pnl_grid, scenario_var
from volsurface.risk.portfolio import PortfolioPosition, aggregate_greeks, portfolio_value
from volsurface.risk.scenarios import scenario_table
from volsurface.viz.plots import plot_heatmap, plot_smile, plot_surface

st.set_page_config(page_title="Volatility Surface & Options Pricing Lab", layout="wide")
st.title("Volatility Surface & Options Pricing Lab")

with st.sidebar:
    st.header("Inputs")
    spot = st.number_input("Spot", value=100.0, min_value=1.0)
    rate = st.number_input("Risk-free rate", value=0.05, format="%.4f")
    dividend = st.number_input("Dividend yield", value=0.01, format="%.4f")
    base_vol = st.number_input("Base volatility", value=0.2, format="%.4f")
    skew = st.number_input("Skew", value=0.1, format="%.4f")
    curvature = st.number_input("Curvature", value=0.05, format="%.4f")
    selected_expiry = st.selectbox("Expiration", [0.25, 0.5, 1.0, 2.0], index=2)
    option_type = st.selectbox("Option type", ["call", "put"])
    model_choice = st.selectbox("Pricing model", ["Black-Scholes", "Binomial", "Monte Carlo"])
    steps = st.slider("Binomial steps", min_value=20, max_value=500, value=100)
    paths = st.slider("Monte Carlo paths", min_value=1000, max_value=20000, value=5000, step=1000)
    seed = st.number_input("Random seed", value=42, step=1)

pricing_tab, greeks_tab, iv_tab, surface_tab, portfolio_tab, comparison_tab = st.tabs(
    ["Pricing Engine", "Greeks", "Implied Volatility", "Volatility Surface", "Portfolio Risk", "Model Comparison"]
)

with pricing_tab:
    st.subheader("Option pricing")
    strike = st.number_input("Strike", value=100.0, min_value=1.0)
    expiry = st.number_input("Expiry (years)", value=1.0, min_value=0.01, format="%.4f")
    if st.button("Price option"):
        bs = bs_price(option_type, spot, strike, expiry, rate, dividend, base_vol)
        tree = binomial_tree_price(option_type, spot, strike, expiry, rate, dividend, base_vol, steps=steps)
        mc = monte_carlo_price(option_type, spot, strike, expiry, rate, dividend, base_vol, paths=paths, seed=int(seed))
        st.metric("Black-Scholes", f"{bs:.4f}")
        st.metric("Binomial", f"{tree:.4f}")
        st.metric("Monte Carlo", f"{mc['price']:.4f}")
        st.metric("Monte Carlo CI", f"[{mc['confidence_interval'][0]:.4f}, {mc['confidence_interval'][1]:.4f}]")

with greeks_tab:
    st.subheader("Greeks")
    strike_greek = st.number_input("Greek strike", value=100.0, min_value=1.0, key="greek_strike")
    expiry_greek = st.number_input("Greek expiry", value=1.0, min_value=0.01, format="%.4f", key="greek_expiry")
    greeks = analytic_greeks(option_type, spot, strike_greek, expiry_greek, rate, dividend, base_vol)
    fin = finite_difference_greeks(option_type, spot, strike_greek, expiry_greek, rate, dividend, base_vol)
    st.dataframe(pd.DataFrame([greeks, fin], index=["analytic", "finite_difference"]))

with iv_tab:
    st.subheader("Synthetic chain and IV recovery")
    chain = generate_synthetic_chain(spot=spot, expiries=[selected_expiry], base_vol=base_vol, skew=skew, curvature=curvature)
    st.dataframe(chain.head(10))
    if st.button("Recover implied vol"):
        results = []
        for _, row in chain.iterrows():
            res = implied_volatility(option_type, spot, row["strike"], row["expiry_years"], rate, dividend, row["mid_price"])
            if res is not None:
                results.append({"strike": row["strike"], "expiry": row["expiry_years"], "recovered_iv": res["implied_volatility"], "true_iv": row["implied_volatility"], "error": res["implied_volatility"] - row["implied_volatility"]})
        if results:
            iv_df = pd.DataFrame(results)
            st.dataframe(iv_df)
            st.plotly_chart(plot_smile(iv_df.assign(expiry_years=iv_df["expiry"])))

with surface_tab:
    st.subheader("Volatility surface")
    chain_surface = generate_synthetic_chain(spot=spot, base_vol=base_vol, skew=skew, curvature=curvature)
    st.plotly_chart(plot_surface(chain_surface))
    st.plotly_chart(plot_heatmap(chain_surface))

with portfolio_tab:
    st.subheader("Portfolio risk")
    positions = [
        PortfolioPosition(option_type="call", strike=100.0, expiry_years=0.5, quantity=2.0, spot=spot, rate=rate, dividend=dividend, volatility=base_vol),
        PortfolioPosition(option_type="put", strike=100.0, expiry_years=0.5, quantity=-1.0, spot=spot, rate=rate, dividend=dividend, volatility=base_vol),
    ]
    st.metric("Portfolio value", f"{portfolio_value(positions):.4f}")
    st.metric("Aggregate Greeks", f"{aggregate_greeks(positions)}")
    pnl = pnl_grid([80, 90, 100, 110, 120], [0.1, 0.2, 0.3], portfolio_value(positions))
    st.dataframe(pd.DataFrame(pnl, index=[80, 90, 100, 110, 120], columns=[0.1, 0.2, 0.3]))
    st.metric("Scenario VaR", f"{scenario_var([0.01, -0.02, 0.03, -0.01, 0.02]):.4f}")
    st.dataframe(scenario_table(spot, base_vol, rate))

with comparison_tab:
    st.subheader("Model comparison")
    st.write("This tab compares the pricing models and method sensitivity over a small grid of scenarios.")
