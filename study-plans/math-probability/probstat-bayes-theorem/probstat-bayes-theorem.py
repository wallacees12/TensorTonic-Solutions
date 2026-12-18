def bayes_theorem(p_a: float, p_b_given_a: float, p_b_given_not_a: float) -> float:
    """
    Returns the posterior probability. Rounding to four decimals is optional.
    """
    p_b = p_b_given_a * p_a + p_b_given_not_a*(1-p_a)
    p_a_b = (p_b_given_a * p_a) / p_b

    return p_a_b