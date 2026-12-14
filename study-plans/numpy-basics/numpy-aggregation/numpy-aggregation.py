import numpy as np

def summarize(data: list, axis: int) -> np.ndarray:
    """
    Returns float64 rows of mean, standard deviation, minimum, and maximum.
    """
    data = np.asarray(data, dtype=np.float64)
    means = np.mean(data, axis = axis)
    stds = np.std(data, axis = axis)
    mins = np.min(data, axis = axis)
    maxs = np.max(data, axis = axis)

    return np.stack([
        means,
        stds,
        mins,
        maxs
    ])
