import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    mapping = {
        "l1" : 1,
        "l2": 2,
        "max": np.inf
    }
    matrix = np.asarray(matrix, dtype=np.float64)
    if axis is None:
        norm = np.linalg.norm(matrix.ravel(), ord=mapping[norm_type])
    else:
        norm = np.linalg.norm(matrix, ord=mapping[norm_type], axis=axis, keepdims=True)
    
    norm = np.where(norm == 0, 1, norm)

    return matrix / norm