import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    # Write code here
    X = np.asarray(X, dtype=np.float64)
    n = X.shape[0]
    mu = np.mean(X, axis=0)
    X_c = X - mu
    C = (1/(n-1)) * X_c.T @ X_c
    eigenvals, eigenvectors = np.linalg.eigh(C)
    top_k = eigenvectors[:, ::-1][:,:k]
    
    X_proj = X_c @ top_k

    return X_proj