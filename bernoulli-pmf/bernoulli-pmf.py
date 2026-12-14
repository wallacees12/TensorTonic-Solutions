import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    pmf = [p if v == 1 else 1 - p for v in x ]
    res = {
        "pmf": pmf,
        "mean": p,
        "variance": p*(1-p)
    }


    
    return res