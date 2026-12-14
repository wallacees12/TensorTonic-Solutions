import numpy as np

def angle_features(angles: list) -> np.ndarray:
    """
    Returns a (3, n) float64 array with sine, cosine, and tangent rows.
    """

    angles = np.asarray(angles, dtype=np.float64)
    sines = np.sin(angles)
    cosines = np.cos(angles)
    tangents = np.tan(angles)

    
    return np.stack([sines, cosines, tangents])
