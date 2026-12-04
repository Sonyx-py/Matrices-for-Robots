import numpy as np

def transpose(A:np.array)->np.array:
    '''
        My implementation of transposing a matrix
    '''
    # Relevance: For a two-dimension matrix, considering a 2D view of a Robotic Arm, the transpose of a matrix is equivalent to rotating
    # the arm back or forth about thesame joint axis
    new_matrix = []
    n_rows, n_cols = A.shape
    for column in range(n_cols):
        new_row = []
        for row in range(n_rows):
            # We are flipping the row and column indices to get the transposed value
            new_row.append(A[row][column])
        new_matrix.append(new_row)
    return np.array(new_matrix) # Returning the new matrix as a numpy array

if __name__ == "__main__":
    A = np.array([
        [3,4,5],
        [4,5,0],
    ])
