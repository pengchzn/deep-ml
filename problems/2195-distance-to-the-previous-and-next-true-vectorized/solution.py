import numpy as np

def true_distances(mask):
    """Distance to the previous and next True along the last axis, -1 where none exists."""
    mask = np.asarray(mask, dtype=bool)
    if mask.shape[-1] == 0:
        empty = np.empty(mask.shape, dtype=int).tolist()
        return {"prev": empty, "next": empty}
    
    idx = np.arange(mask.shape[-1])

    def _prev_dist(m):
        last_true = np.maximum.accumulate(np.where(m, idx, -1), axis=-1)
        return np.where(last_true == -1, -1, idx - last_true)
    
    prev_arr = _prev_dist(mask)
    next_arr = _prev_dist(mask[..., ::-1])[...,::-1]
    return {"prev": prev_arr.tolist(), "next": next_arr.tolist()}