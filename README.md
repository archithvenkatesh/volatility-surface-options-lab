# Volatility Surface & Options Pricing Lab

Volatility Surface & Options Pricing Lab is a production-style Python project for pricing vanilla options, calibrating implied volatility, building synthetic volatility surfaces, and performing portfolio risk analysis. It is designed to feel like a serious research and risk tool rather than a toy calculator.

## What this project does

- Implements Black-Scholes, binomial tree, and Monte Carlo pricing for European and American-style options.
- Computes analytic and finite-difference Greeks for Delta, Gamma, Vega, Theta, and Rho.
- Calibrates implied volatility from market prices using a robust Brent solver.
- Builds synthetic option chains with volatility smiles and term structure effects.
- Visualizes implied volatility surfaces and pricing errors through Plotly.
- Includes an interactive Streamlit dashboard for exploration and presentation.

## Why options pricing matters

Options pricing is central to modern trading, hedging, valuation, and risk management. Firms use pricing engines to estimate fair value, hedge sensitivity, and stress-test portfolios under changing market conditions.

## What volatility smiles and surfaces are

A volatility smile is the pattern where implied volatility differs by strike and maturity. A volatility surface extends this across both strike and maturity, capturing the market’s view of skew and term structure.

## Why implied volatility is solved backwards

Market prices are observed, but volatility is not. The project treats volatility as the latent parameter that makes the model price match the observed market price, which is why implied volatility is solved backwards from market data.

## Model notes

### Black-Scholes assumptions
- Lognormal price dynamics
- Constant volatility and interest rates
- No arbitrage and frictionless markets

### Binomial tree intuition
- Discretizes price evolution over time
- Useful for path-dependent and early exercise features

### Monte Carlo intuition
- Simulates many possible future paths under geometric Brownian motion
- Naturally extends to more complex payoffs and risk scenarios

## Greeks and risk interpretation

- Delta: sensitivity to spot moves
- Gamma: curvature of option value with respect to spot
- Vega: sensitivity to implied volatility
- Theta: time decay
- Rho: sensitivity to rate changes

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run tests:

```bash
PYTHONPATH=src pytest -q
```

Launch the dashboard:

```bash
streamlit run streamlit_app.py
```

## Example screenshots

Placeholder for screenshots of the Streamlit dashboard.

## Example results

The project generates example metrics in [results/example_metrics.csv](results/example_metrics.csv).

## Resume bullet examples

- Built a Python options pricing and risk analytics engine implementing Black-Scholes, binomial tree, and Monte Carlo models with Greeks, implied volatility calibration, and scenario-based portfolio stress testing.
- Constructed synthetic volatility smiles and surfaces across strike-expiry grids, recovering implied volatility from option prices and visualizing skew, term structure, and pricing error through an interactive Streamlit dashboard.
- Developed portfolio risk tools for aggregating Delta, Gamma, Vega, Theta, and Rho exposure across multi-option positions, enabling stress testing under spot, volatility, rate, and time-decay scenarios.

## Future improvements

- Heston model
- Local volatility model
- SABR calibration
- Real option chain ingestion
- Order book data integration
- Delta hedging simulator
- GPU Monte Carlo acceleration
