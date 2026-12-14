import numpy as np

def linear_regression_from_scratch(X: list, y: list, lr: float, epochs: int) -> tuple:
    X = np.asarray(X, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    N, D = X.shape
    w = np.zeros(D)
    b = 0.0

    for _ in range(epochs):
        r = X @ w + b - y                      # residuals ŷ − y, shape (N,)
        w -= lr * (2 / N) * (X.T @ r)          # (D, N) @ (N,) → (D,)
        b -= lr * (2 / N) * r.sum()            # scalar
    return w.tolist(), float(b)