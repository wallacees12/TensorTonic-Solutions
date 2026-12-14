import numpy as np

def recalibrate_after_downsampling(p: list, negative_keep_rate: float) -> np.ndarray:
    """
    Returns the corrected probabilities for a model trained after keeping only a fraction of the negatives.
    """
    if negative_keep_rate == 1.0 or negative_keep_rate == 1:
        return np.asarray(p, dtype=np.float64)
        
    p = np.asarray(p, dtype=np.float64)
    q = p / (p + ((1-p) / negative_keep_rate))

    return q
