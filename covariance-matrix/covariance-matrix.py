import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X, dtype=np.float64)
    M, N = X.shape
    mu = np.mean(X, axis=0) # means across columns
    X_c = X - mu
    sigma = (X_c.T @ X_c) / (M - 1)
    return sigma