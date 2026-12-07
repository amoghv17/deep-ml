import numpy as np


def partitioned_inverse(M, k):
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    H_inv = np.linalg.inv(H)
    S = E - F @ H_inv @ G
    S_inv = np.linalg.inv(S)

    top_left = S_inv
    top_right = -S_inv @ F @ H_inv
    bottom_left = -H_inv @ G @ S_inv
    bottom_right = H_inv + H_inv @ G @ S_inv @ F @ H_inv

    return np.block([
        [top_left, top_right],
        [bottom_left, bottom_right],
    ])


def block_slogdet(M, k):
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    S = E - F @ np.linalg.solve(H, G)

    sign_s, logabs_s = np.linalg.slogdet(S)
    sign_h, logabs_h = np.linalg.slogdet(H)

    return sign_s * sign_h, logabs_s + logabs_h


def bordered_inverse(A_inv, b, c):
    A_inv = np.asarray(A_inv)
    b = np.asarray(b).reshape(-1)

    x = A_inv @ b
    s = c - b @ x

    if abs(s) < 1e-12:
        raise ValueError("Schur complement is too close to zero")

    top_left = A_inv + np.outer(x, x) / s
    top_right = (-x / s).reshape(-1, 1)
    bottom_left = (-x / s).reshape(1, -1)
    bottom_right = np.array([[1 / s]])

    return np.block([
        [top_left, top_right],
        [bottom_left, bottom_right],
    ])