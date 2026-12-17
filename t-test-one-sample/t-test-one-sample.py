import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    x = np.asarray(x, dtype=np.float64)
    n = x.size
    mu = np.mean(x)
    sd = np.sqrt(np.sum((x - mu) ** 2) / (n - 1))  # or simply: np.std(x, ddof=1)
    t = (mu - mu0) / (sd / np.sqrt(n))
    return float(t)