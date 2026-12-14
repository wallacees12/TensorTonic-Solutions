def independence_test(p_a: float, p_b: float, p_a_and_b: float) -> dict:
    """
    Returns the product and independence decision in a dictionary. Rounding the product is optional.
    """
    return {"p_a_times_p_b": p_a * p_b,
           "is_independent": False if p_a * p_b != p_a_and_b else True} 