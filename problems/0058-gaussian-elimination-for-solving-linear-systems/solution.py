import numpy as np

def gaussian_elimination(A, b):
    """
    Solves the system Ax = b using Gaussian Elimination with partial pivoting.
    
    :param A: Coefficient matrix
    :param b: Right-hand side vector
    :return: Solution vector x
    """

    # Make float copies so elimination doesn't modify the inputs.
    A = np.array(A, dtype=float, copy=True)
    b = np.array(b, dtype=float, copy=True)
    n = len(b)

    # Forward elimination with partial pivoting.
    for col in range(n):
        # Find the largest available pivot in this column.
        pivot_row = col + np.argmax(np.abs(A[col:, col]))

        if A[pivot_row, col] == 0:
            raise ValueError("Matrix is singular; no unique solution exists")

        # Swap the pivot row into place in both A and b.
        A[[col, pivot_row]] = A[[pivot_row, col]]
        b[[col, pivot_row]] = b[[pivot_row, col]]

        # Eliminate the entries below the pivot.
        for row in range(col + 1, n):
            multiplier = A[row, col] / A[col, col]
            A[row, col:] -= multiplier * A[col, col:]
            b[row] -= multiplier * b[col]

    # Back substitution.
    x = np.zeros(n)

    for row in range(n - 1, -1, -1):
        known_terms = A[row, row + 1:] @ x[row + 1:]
        x[row] = (b[row] - known_terms) / A[row, row]

    return x
