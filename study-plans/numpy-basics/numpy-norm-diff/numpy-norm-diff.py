import numpy as np

def norm_diff(a: list, b: list, lo: float, hi: float) -> np.ndarray:
    a = np.clip(np.asarray(a, dtype=np.float64), lo, hi)
    b = np.clip(np.asarray(b, dtype=np.float64), lo, hi)
    return np.abs(a - b) / (hi - lo)