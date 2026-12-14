def basic_probability(p_a: float, p_b: float, p_a_and_b: float) -> list:
    """
    Returns four probability values in the required order. Rounding them to four decimals is optional.
    """
    P_a_or_b = p_a + p_b - p_a_and_b
    P_a_comp = 1 - p_a
    P_b_comp = 1- p_b
    P_a_b_comp = p_a - p_a_and_b
    return [P_a_or_b, P_a_comp, P_b_comp, P_a_b_comp]