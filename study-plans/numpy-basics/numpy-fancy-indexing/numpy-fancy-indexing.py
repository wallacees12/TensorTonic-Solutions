import numpy as np

def select_by_index(arr: list, indices: list, axis: int) -> np.ndarray:
    """
    Returns a 2D float64 array of the selected rows or columns.
    """
    arr = np.asarray(arr, dtype=np.float64)
    idx = np.array(indices, dtype=np.int32)
    if axis == 0:
        return arr[idx]
    return arr[:, idx]
