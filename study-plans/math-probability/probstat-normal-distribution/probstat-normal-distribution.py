from scipy.stats import norm

def normal_distribution(mu: float, sigma: float, x: float) -> dict:
    """
    Returns the z-score, CDF, PDF, and one-standard-deviation probability.
    """
    z = (x - mu) / sigma
    cdf = norm.cdf(x, loc=mu, scale=sigma)
    pdf = norm.pdf(x, loc=mu, scale=sigma)
    prob_1std = norm.cdf(1.0) - norm.cdf(-1.0)

    return {
        "z_score": float(z),
        "cdf": float(cdf),
        "pdf": float(pdf),
        "prob_within_1_std": float(prob_1std),
    }
