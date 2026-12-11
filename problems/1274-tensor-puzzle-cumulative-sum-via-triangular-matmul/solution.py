import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    # Your code here
    idx = np.arange(a.shape[0])
    L = (idx[:, None] >= idx[None, :]).astype(a.dtype)
    return L @ a
