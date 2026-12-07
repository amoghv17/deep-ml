import numpy as np


def woodbury_solve(sigma_diag, X, B):
    sigma_diag = np.asarray(sigma_diag)
    X = np.asarray(X)
    B = np.asarray(B)

    # Apply the inverse diagonal matrix without constructing it.
    sigma_inv_X = X / sigma_diag[:, None]

    if B.ndim == 1:
        sigma_inv_B = B / sigma_diag
    else:
        sigma_inv_B = B / sigma_diag[:, None]

    # This is the only linear system solved, and it is D × D.
    small_matrix = np.eye(X.shape[1]) + X.T @ sigma_inv_X
    correction = np.linalg.solve(small_matrix, X.T @ sigma_inv_B)

    return sigma_inv_B - sigma_inv_X @ correction


def sherman_morrison(A_inv, u, v):
    A_inv = np.asarray(A_inv)
    u = np.asarray(u)
    v = np.asarray(v)

    left = A_inv @ u
    right = v @ A_inv
    denominator = 1 + v @ left

    if denominator == 0:
        raise ValueError("The rank-one update is singular")

    return A_inv - np.outer(left, right) / denominator


def logdet_rank_one_update(logdet_A, A_inv, u, v):
    A_inv = np.asarray(A_inv)
    u = np.asarray(u)
    v = np.asarray(v)

    factor = 1 + v @ (A_inv @ u)

    if factor <= 0:
        raise ValueError("The updated determinant is not positive")

    return float(logdet_A + np.log(factor))