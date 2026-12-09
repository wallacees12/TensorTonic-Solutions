import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.asarray(A, float)
    N,M = A.shape
    A_trans = np.full((M,N), 0)

    for i in range(N):
        for j in range(M):
            A_trans[j][i] = A[i][j]

    return A_trans