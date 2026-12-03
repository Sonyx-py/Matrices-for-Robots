import numpy as np
from typing import Optional

def dot_product(A:np.array, B:np.array)-> Optional[float]:
    '''
        My implementation of a dot product using the conventional numpy for representation
    '''
    # Ensuring that they are of thesame shape
    if not A.shape==B.shape:
        return None

    total = 0
    for column in range(A.shape[0]-1):
        for row in range(A.shape[1]-1):
            # representation of summation
            total += A[column][row]*B[row][column]
    return total


A = np.array([
    [3,4,5],
    [4,5,0],
])
B = np.array([
    [4,3,22],
    [55, 3, 0]
])

print(dot_product(A,B))