import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    x = np.asarray(x, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)

    # manually 
    rs = 0
    for xval,yval in zip(x,y, strict=True):
        rs += xval * yval
        # doesnt raise an error value?
        
    return np.dot(x,y)