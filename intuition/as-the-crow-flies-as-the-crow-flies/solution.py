import numpy as np

def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are】
    a = np.asarray(a)
    b = np.asarray(b)
    return float(np.linalg.norm(a - b))
