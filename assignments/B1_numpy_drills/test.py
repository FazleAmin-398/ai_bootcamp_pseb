
import numpy as np
def evens(n: int) -> np.ndarray:

    n = n + 1 if n % 2 == 0 else n
    return np.arange(0, n, 2)