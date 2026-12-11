import numpy as np

def flatten(A: np.ndarray) -> np.ndarray:
    """Row-major flatten of 2-D array A without reshape/ravel."""
    # Your code here
    nrows, ncols = A.shape
    if nrows == 0 or ncols == 0:
        return np.empty(0, dtype=A.dtype)
    k = np.arange(nrows * ncols)
    return A[k // ncols, k % ncols]
