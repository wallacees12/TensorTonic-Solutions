import numpy as np

def reshape_array(data: list, operation: str) -> np.ndarray:
    """
    Returns a float64 array with the shape selected by operation.
    """
    op = operation
    data = np.asarray(data, dtype=np.float64)

    if op == 'flatten':
        return data.flatten() # can also use ravel() # more memory efficient
    if op == 'transpose':
        return data.transpose() # or data.T
    if op == 'add_batch':
        data = np.expand_dims(data, axis=0)
        return data
