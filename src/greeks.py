import numpy as np
from scipy.stats import norm
from black_scholes import d1, d2


def call_greeks(S, K, T, r, sigma):
    D1 = d1(S, K, T, r, sigma)
    D2 = d2(S, K, T, r, sigma)
    pdf = norm.pdf(D1)
    return {
        "Delta": norm.cdf(D1),
        "Gamma": pdf / (S * sigma * np.sqrt(T)),
        "Theta": -(S * pdf * sigma) / (2 * np.sqrt(T)) - r * K * np.exp(-r * T) * norm.cdf(D2),
        "Vega": S * pdf * np.sqrt(T),
        "Rho": K * T * np.exp(-r * T) * norm.cdf(D2),
    }


def put_greeks(S, K, T, r, sigma):
    D1 = d1(S, K, T, r, sigma)
    D2 = d2(S, K, T, r, sigma)
    pdf = norm.pdf(D1)
    return {
        "Delta": norm.cdf(D1) - 1,
        "Gamma": pdf / (S * sigma * np.sqrt(T)),
        "Theta": -(S * pdf * sigma) / (2 * np.sqrt(T)) + r * K * np.exp(-r * T) * norm.cdf(-D2),
        "Vega": S * pdf * np.sqrt(T),
        "Rho": -K * T * np.exp(-r * T) * norm.cdf(-D2),
    }
