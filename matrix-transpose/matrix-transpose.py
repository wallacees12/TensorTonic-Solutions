import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.asarray(A)
    N, M = A.shape
    out = np.empty((M, N), dtype=A.dtype)   # new array: shape flips from N×M to M×N
    for i in range(N):                      # every row...
        for j in range(M):                  # ...and every column, no // 2
            out[j, i] = A[i, j]             # read from A, write to out: nothing is overwritten
    return out
