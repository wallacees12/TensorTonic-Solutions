import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    # Write code here
    y = np.asarray(y, dtype=int)
    if num_classes is None:
        num_classes = int(y.max()) + 1 if y.size > 0 else 0

    out = np.zeros((len(y), num_classes), dtype=float)
    out[np.arange(len(y)),y] = 1
    return out