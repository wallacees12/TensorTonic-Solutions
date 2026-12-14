import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    def pmf(i: int) -> float:
        return math.comb(n,i) * p**i * (1-p) **(n-i)
    return {"pmf": float(pmf(k)),
            "cdf": float(sum(pmf(i) for i in range(k+1)))}
        
    