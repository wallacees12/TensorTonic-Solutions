def bayesian_update(prior_alpha: float, prior_beta: float, successes: int, failures: int) -> dict:
    """
    Returns posterior parameters and prior and posterior means.
    """
    alpha_post = prior_alpha + successes
    beta_post = prior_beta + failures

    return {
        "posterior_alpha": alpha_post,
        "posterior_beta": beta_post,
        "posterior_mean": alpha_post / (alpha_post + beta_post),
        "prior_mean": prior_alpha / (prior_alpha + prior_beta)
    }
