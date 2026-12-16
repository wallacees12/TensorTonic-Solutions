import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    a, b = (np.asarray(v, dtype=float) for v in (a, b))
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    if denom == 0:                      # check before dividing: no nan, no warning
        return 0.0
    return float(np.dot(a, b) / denom)