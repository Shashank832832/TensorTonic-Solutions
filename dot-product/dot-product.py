def dot_product(x: list, y: list) -> float:
    if len(x) != len(y):
        raise ValueError("Inputs must have the same length.")
    return float(sum(a * b for a, b in zip(x, y)))