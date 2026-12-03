import numpy as np


# def transpose(A:np.array)->np.array:
#     new_matrix = np.array([[]])
#     for column in range(A.shape[0]-1):
#         new_row = [[]]
#         for row in range(A.shape[1]-1):
#             new_row[0].append(A[column][row])
#         np.append(new_matrix, new_row, axis=0)
#     return new_matrix

def transpose(A:np.array)->np.array:
    '''
        My implementation of transposing a matrix
    '''
    new_matrix = []
    n_rows, n_cols = A.shape
    for column in range(n_cols):
        new_row = []
        for row in range(n_rows):
            # We are flipping the row and column indices to get the transposed value
            new_row.append(A[row][column])
        new_matrix.append(new_row)
    return np.array(new_matrix) # Returning the new matrix as a numpy array

A = np.array([
    [3,4,5],
    [4,5,0],
])

print(transpose(A))