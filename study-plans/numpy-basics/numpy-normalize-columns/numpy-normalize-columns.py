import numpy as np

def normalize(data: list) -> np.ndarray:
    """
    Returns a float64 matrix standardized independently by column.
    """
    data = np.asarray(data, dtype=np.float64)
    means = np.mean(data, axis = 0)
    sds = np.std(data, axis=0)
    data = (data - means) / sds
    return data
    
