from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x = np.asarray(x, dtype = np.float64)
    vals, counts = np.unique(x, return_counts=True)
    return {
        "mean": np.mean(x),
        "median": np.median(x),
        "mode": float(vals[np.argmax(counts)])
    }