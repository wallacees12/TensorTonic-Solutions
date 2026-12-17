from math import exp

def exponential_distribution(lam: float, t: float) -> dict:
    """
    Returns the PDF, CDF, survival probability, mean, and variance.
    """
    f_t = lam * exp(-lam * t)
    F_t = 1 -  exp(-lam * t)
    S_t = exp(-lam * t)
    mu = 1 / lam
    var = 1 / lam**2
    
    return {
        "cdf": F_t,
        "mean": mu,
        "pdf": f_t,
        "survival": S_t,
        "variance": var
    }
