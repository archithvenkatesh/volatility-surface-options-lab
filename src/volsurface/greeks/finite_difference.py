from __future__ import annotations

from volsurface.models.black_scholes import bs_price


def finite_difference_greeks(option_type: str, S: float, K: float, T: float, r: float, q: float, sigma: float) -> dict[str, float]:
    h_s = 0.01 * S
    h_sigma = 0.001
    h_t = 1e-4

    price_center = bs_price(option_type, S, K, T, r, q, sigma)
    price_up = bs_price(option_type, S + h_s, K, T, r, q, sigma)
    price_down = bs_price(option_type, S - h_s, K, T, r, q, sigma)
    delta = (price_up - price_down) / (2 * h_s)

    price_gamma_up = bs_price(option_type, S + h_s, K, T, r, q, sigma)
    price_gamma_down = bs_price(option_type, S - h_s, K, T, r, q, sigma)
    price_gamma_center = bs_price(option_type, S, K, T, r, q, sigma)
    gamma = (price_gamma_up - 2 * price_gamma_center + price_gamma_down) / (h_s * h_s)

    price_vega_up = bs_price(option_type, S, K, T, r, q, sigma + h_sigma)
    price_vega_down = bs_price(option_type, S, K, T, r, q, sigma - h_sigma)
    vega = (price_vega_up - price_vega_down) / (2 * h_sigma)

    price_theta_up = bs_price(option_type, S, K, T + h_t, r, q, sigma)
    price_theta_down = bs_price(option_type, S, K, T - h_t, r, q, sigma)
    theta = (price_theta_down - price_theta_up) / (2 * h_t)

    price_rho_up = bs_price(option_type, S, K, T, r + 0.001, q, sigma)
    price_rho_down = bs_price(option_type, S, K, T, r - 0.001, q, sigma)
    rho = (price_rho_up - price_rho_down) / (0.002)

    return {"delta": float(delta), "gamma": float(gamma), "vega": float(vega), "theta": float(theta), "rho": float(rho)}
