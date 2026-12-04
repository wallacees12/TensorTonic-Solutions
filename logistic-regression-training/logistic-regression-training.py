import numpy as np

def _sigmoid(z: np.ndarray) -> np.ndarray:
    """
    Returns elementwise sigmoid values.
    """
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))

def train_logistic_regression(X: np.ndarray, y: np.ndarray, lr: float = 0.1, steps: int = 1000) -> tuple[np.ndarray, float]:
    """
    Returns the trained weights and bias as (w, b).
    """
    # Write code here
    X  = np.asarray(X, float)
    y  = np.asarray(y, float)
    N, D = X.shape # number of elements * number of training rows
    w = np.zeros(D) # weights 
    b = 0.0
    for _ in range(steps):
        logits = X @ w + b # forward pass
        pred = _sigmoid(logits) # activation function
        grad_w = X.T @ (pred - y) / N
        grad_b = np.mean(pred - y)
        w -= lr *grad_w
        b -= lr * grad_b
    return w, b
    