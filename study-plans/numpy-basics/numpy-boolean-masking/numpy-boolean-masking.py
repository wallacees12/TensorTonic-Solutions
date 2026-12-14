import numpy as np

def row_summary(data: list, threshold: float) -> np.ndarray:
    """
    Returns a float64 array of shape (3, m, n): mask, any-row, all-row.
    """
    arr = np.asarray(data, dtype=np.float64)
    mask = arr > threshold

    keepany = mask.any(axis=1, keepdims=True)
    keepall = mask.all(axis=1, keepdims=True)

    return np.stack([
        mask.astype(np.float64),
        np.where(keepany, arr, 0.0),
        np.where(keepall, arr, 0.0)
    ])
    
    
