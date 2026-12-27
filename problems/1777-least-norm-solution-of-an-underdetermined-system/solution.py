import numpy as np


def min_norm_solution(A, b):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)

    # Solve (A A.T) y = b, then calculate x = A.T y.
    y = np.linalg.solve(A @ A.T, b)
    return A.T @ y


def min_norm_via_kkt(A, b):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    m, n = A.shape

    # Stationarity conditions:
    # 2x + A.T @ lambda = 0
    # A @ x = b
    kkt_matrix = np.block([
        [2 * np.eye(n), A.T],
        [A,             np.zeros((m, m))]
    ])
    rhs = np.concatenate([np.zeros(n), b])

    solution = np.linalg.solve(kkt_matrix, rhs)
    x = solution[:n]
    lam = solution[n:]

    return x, lam


def min_norm_from_particular(A, x_p):
    A = np.asarray(A, dtype=float)
    x_p = np.asarray(x_p, dtype=float)

    # Project x_p onto the row space of A. This removes its
    # component in the null space while preserving A @ x_p.
    y = np.linalg.solve(A @ A.T, A @ x_p)
    return A.T @ y