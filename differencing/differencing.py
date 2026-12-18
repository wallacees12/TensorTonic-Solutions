def differencing(series: list, order: int) -> list:
    """
    Returns the series after the requested differencing order.
    """
    # Write code here
    old = list(series)
    for _ in range(order):
        curr = old
        old = []
        for i in range(len(curr) - 1):
            old.append(curr[i+1] - curr[i])

    return old