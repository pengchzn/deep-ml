import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    # Your code here
    idx = np.arange(g.shape[0])
    dest = np.cumsum(g) - 1
    M = ((idx[:, None] == dest[None, :]) & g[None, :]).astype(v.dtype)
    return M @ v
