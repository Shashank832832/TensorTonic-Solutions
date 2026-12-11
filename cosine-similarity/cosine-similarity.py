import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    n_a = np.linalg.norm(a)
    n_b = np.linalg.norm(b)
    if n_a == 0 or n_b == 0:
        return 0.0
    return float(np.dot(a,b)/(n_a*n_b))
    pass