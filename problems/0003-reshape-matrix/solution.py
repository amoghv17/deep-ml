import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    a_rows = len(a)
    a_cols = len(a[0])
    #print(a_rows)
    #print(a_cols)
    if a_rows * a_cols != new_shape[0] * new_shape[1]:
        return []

    flat = []
    for row in range(a_rows):
        for col in range(a_cols):
            flat.append(a[row][col])
    #print(flat)
    reshaped_matrix = np.array(flat)
    reshaped_matrix = np.reshape(reshaped_matrix, new_shape)
    reshaped_matrix = reshaped_matrix.tolist()     
    return reshaped_matrix
    pass