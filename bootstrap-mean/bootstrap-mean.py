import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    x = np.asarray(x, dtype=np.float64)
    n = x.size
    alpha = (1.0 - ci) / 2.0

    rng = np.random.default_rng(seed)
    samples = rng.choice(x, size=(n_bootstrap, n), replace=True)
    means = samples.mean(axis=1)

    lower, upper = np.quantile(means, [alpha, 1.0 - alpha])

    return {
        "bootstrap_mean": float(np.mean(means)),
        "lower": float(lower),
        "upper": float(upper)
    }