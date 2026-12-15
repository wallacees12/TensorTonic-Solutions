from math import comb

def binomial_distribution(n: int, p: float, threshold: int) -> dict:
    """
    Returns the PMF, mean, variance, and probability at least threshold.
    """
    def pmf(n,k):
        return comb(n,k) * p**k * (1 - p) ** (n - k)
    pmfs = [pmf(n,x) for x in range(n+1)]
    return {
        "mean": n * p,
        "pmf" : pmfs,
        "variance" : n* p * ( 1 - p),
        "prob_at_least": sum(pmfs[threshold:])
    }
