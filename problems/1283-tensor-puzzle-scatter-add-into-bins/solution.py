import numpy as np

def scatter_add(values: np.ndarray, indices: np.ndarray, n_bins: int) -> np.ndarray:
    """Sum values into bins given by indices."""
    # Your code here
    values = np.asarray(values)
    indices = np.asarray(indices)
    M = (np.arange(n_bins)[:, None] == indices[None, :]).astype(values.dtype)
    return M @ values
