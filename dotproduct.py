import numpy as np
from typing import Optional

def dot_product(A:np.ndarray, B:np.ndarray)-> Optional[float]:
    '''
        My implementation of a dot product using the conventional numpy for representation
    '''
    # What this operation does is to check how aligned two matrices are with each other.
    # Ensuring that they are of thesame shape
    if not A.shape==B.shape:
        raise ValueError("Incompatible shape")

    total = 0
    nrows, ncols = A.shape
    for column in range(ncols):
        for row in range(nrows):
            # representation of summation
            total += A[row, column]*B[row, column]
    return total

if __name__ == "__main__":
    A = np.array([
        [3,4,5],
        [4,5,0],
    ])
    B = np.array([
        [4,3,22],
        [55, 3, 0]
    ])

    print(dot_product(A,B))