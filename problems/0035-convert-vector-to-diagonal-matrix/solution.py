import numpy as np

def make_diagonal(x):
    # Your code here
    l = len(x)
    diag_mat = np.zeros((l, l))
    for i in range(len(x)):
        diag_mat[i, i] = x[i]
    return diag_mat
    pass