def linear_interpolation(values: list) -> list:
    """
    Returns a copy with every missing value interpolated.
    """


    out = list(values)
    prev = None
    for i, v in enumerate(out):
        if v is None:
            continue
        if prev is not None and i - prev > 1:
            l, r = out[prev], v
            for j in range(prev + 1, i):
                t = (j - prev) / (i - prev)
                out[j]= l + t * (r-l)
        prev = i
    return out
        