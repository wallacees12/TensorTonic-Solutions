import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    pmf = [(math.exp(-lam) * lam**z / math.factorial(z)) for z in range(k+1)] 
    return {
        "pmf": pmf[k],
        "cdf": sum(pmf)
    }