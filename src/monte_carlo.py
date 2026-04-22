import numpy as np


def simulate_option_prices(S, K, T, r, sigma, n_sims=100000, seed=42):
    np.random.seed(seed)
    z = np.random.normal(size=n_sims)
    ST = S * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * z)

    call_payoffs = np.maximum(ST - K, 0)
    put_payoffs = np.maximum(K - ST, 0)

    discounted_call_payoffs = np.exp(-r * T) * call_payoffs
    discounted_put_payoffs = np.exp(-r * T) * put_payoffs

    return {
        "terminal_prices": ST,
        "call_payoffs": call_payoffs,
        "put_payoffs": put_payoffs,
        "discounted_call_payoffs": discounted_call_payoffs,
        "discounted_put_payoffs": discounted_put_payoffs,
        "call_price": float(np.mean(discounted_call_payoffs)),
        "put_price": float(np.mean(discounted_put_payoffs)),
        "call_percentiles": tuple(np.percentile(discounted_call_payoffs, [10, 50, 90])),
        "put_percentiles": tuple(np.percentile(discounted_put_payoffs, [10, 50, 90])),
    }
