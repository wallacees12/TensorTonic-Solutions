import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    A = np.asarray(matrix, dtype=np.float64)
    return np.sort(np.linalg.eigvals(A))
    