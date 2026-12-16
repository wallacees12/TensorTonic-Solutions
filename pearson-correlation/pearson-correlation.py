import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    X = np.asarray(X, dtype=np.float64)
    cov = np.cov(X, rowvar=False)          # columns are variables
    std = np.sqrt(np.diag(cov))            # sigma_j from the diagonal
    return cov / np.outer(std, std)