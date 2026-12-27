import numpy as np

def qr_decomposition(A: list[list[float]]) -> tuple[list[list[float]], list[list[float]]]:
    A = np.array(A, dtype=float)
    m, n = A.shape

    if m < n:
        raise ValueError("A must have at least as many rows as columns")

    Q = np.zeros((m, n))
    R = np.zeros((n, n))

    for j in range(n):
        # Start with column j of A.
        v = A[:, j].copy()

        # Remove the part in each previously calculated Q direction.
        for i in range(j):
            R[i, j] = Q[:, i] @ v
            v = v - R[i, j] * Q[:, i]

        # Normalize what remains to create column j of Q.
        R[j, j] = np.linalg.norm(v)
        if R[j, j] == 0:
            raise ValueError("Columns of A must be linearly independent")

        Q[:, j] = v / R[j, j]

    return Q.tolist(), R.tolist()