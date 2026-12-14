import math

def perms_and_combs(n: int, r: int) -> list:
    """
    Returns permutations, combinations, and n factorial as integers.
    """
    return [math.perm(n,r), math.comb(n,r), math.factorial(n)]