import numpy as np

def winsorize(data: list, lo_q: float, hi_q: float) -> np.ndarray:
    """
    Returns float64 slices of clipped values, lower mask, and upper mask.
    """
    data = np.asarray(data, dtype=np.float64)
    lo, hi =  np.percentile(data, [lo_q, hi_q], axis=0)
    return np.stack([
        np.clip(data, lo, hi),
        data < lo,
        data > hi
    ]).astype(np.float64)
    
