import numpy as np


np.set_printoptions(precision=4, suppress=True)

def mat_mul(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    # A way of performing dotproduct for each row of A and Column of B as a pair
    m, n = A.shape        # A is m x n
    n2, p = B.shape       # B is n2 x p
    if n != n2:
        raise ValueError(f"Inner dimensions differ: {A.shape} @ {B.shape}")

    C = np.zeros((m, p))  # the result is m x p
    for i in range(m):            # each row of A
        for j in range(p):        # each column of B
            for k in range(n):    # walk along the shared dimension
                C[i, j] += A[i,k] * B[k,j]
    return C

def rotate(angle: float, points: np.ndarray) -> np.ndarray:
    """
        Rotate a 2D matrix by the specified angle
    """
    # This is the implementation of a rotation matrix for a 2D matrix
    if points.shape[0]!=2:
        raise ValueError(f"Input points must be a 2D matrix with shape (2, n), but got shape {points.shape}")
    angle = np.radians(angle)
    cos_angle = np.cos(angle)
    sin_angle = np.sin(angle)
    rotation_matrix = np.array([[cos_angle, -sin_angle], [sin_angle, cos_angle]]) # must it always be 2x2? yes. If its 2D, then 3d its a th
    return mat_mul(rotation_matrix, points)

def rot(angle:float)->np.ndarray:
    """
        This is meant to return a matrix for the rotation of another matrix\n
        You can pass in the regular degrees and we'd convert it to radians
    """
    angle = np.radians(angle)
    cos_angle = np.cos(angle)
    sin_angle = np.sin(angle)
    return np.array([
        [cos_angle, -sin_angle, 0],
        [sin_angle, cos_angle, 0],
        [0, 0, 1]
    ])

def trans(tx:float, ty:float)->np.ndarray:
    """
        This is meant to return the translation matrix for translating a matrix
    """
    return np.array([
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ])
def cross_2d(a:np.ndarray, b:np.ndarray):
    '''
        This is to return a scalar number
    '''
    if a.shape==b.shape!=(2,):
        raise ValueError("Wrong matrix type")
    return a[0]* b[1] - a[1]*b[0]


    


if __name__ == "__main__":
    A = np.array([
        [3,4,44],
        [4,5,0],
        [5,6,0]
    ])
    B = np.array([
        [4,3,22],
        [55, 3, 0]
    ])
    # Assuming we know the pose of a 2 link robot with 2 joints. Using the DH convention
    # and we want to know the position and orientation of the end effector
    # Te = Rot(theta1).Trans(L1)Rot(theta2).Trans(L2)
    # Where:
    # theta1 = 0
    # L1 = 130
    # theta2 = 90
    # L2 = 100

    theta1 = 30
    joint1 = rot(theta1)
    print("joint1:", joint1)
    T1 = joint1
    T_L1 = trans(130, 0)
    T_L2 = trans(100,0)
    theta2 = 45
    # proof of concept
    TEx = 130*np.cos(np.radians(0)) + 100*np.cos(np.radians(0) + np.radians(theta2))
    TEy = 130*np.sin(np.radians(0)) + 100*np.sin(np.radians(0) + np.radians(theta2))
    print(TEx, TEy)
    
    joint2 = rot(theta2)
    # Using the DH convention
    T2 = mat_mul(T_L1, joint2) # How they are multiplied is important
    product = mat_mul(T1,T2)
    TE = mat_mul(product,T_L2)
    print(TE)
    p_E = TE[0:2,2] # position of end_effector shape
    p_elbow = product[0:2,2] # Joint two position in the base frame
    r1 = p_E-np.array([0,0])
    r2 = p_E -p_elbow
    print("The value")
    print(r1)
    print(p_E)
    print(p_elbow)
    print(cross_2d(np.array([1, 0]), np.array([0, 1]))) 
    # phi = t1 + t2 + t3
    # expected = np.array([[np.cos(phi), -np.sin(phi), x],
    #                     [np.sin(phi),  np.cos(phi), y],
    #                     [0, 0, 1]])
    # assert np.allclose(TE, expected)
    # T_End_Effector = 
    # print(rotate(np.radians(40), A))
    # print()
    # print(mat_mul(A, transpose(A)))