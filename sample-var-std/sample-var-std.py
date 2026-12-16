import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x = np.asarray(x, dtype=np.float64)
    n = len(x)
    mu = np.mean(x)
    variance = np.sum((x - mu) ** 2) / (n-1)
    return {
        "variance": variance,
        "standard_deviation": np.sqrt(variance)
    }