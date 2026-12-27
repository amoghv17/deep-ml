import numpy as np


def forward_sub(L, b):
    """Solve L @ y = b for a lower-triangular matrix L."""
    L = np.asarray(L, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)
    y = np.zeros(n)

    for i in range(n):
        # The earlier values y[:i] are already known.
        known = L[i, :i] @ y[:i]
        y[i] = (b[i] - known) / L[i, i]

    return y


def back_sub(U, y):
    """Solve U @ x = y for an upper-triangular matrix U."""
    U = np.asarray(U, dtype=float)
    y = np.asarray(y, dtype=float)
    n = len(y)
    x = np.zeros(n)

    for i in range(n - 1, -1, -1):
        # The later values x[i+1:] are already known.
        known = U[i, i + 1:] @ x[i + 1:]
        x[i] = (y[i] - known) / U[i, i]

    return x


def chol_solve(A, b):
    """Solve A @ x = b using A = L @ L.T."""
    L = np.linalg.cholesky(A)

    # First solve L @ y = b, then L.T @ x = y.
    y = forward_sub(L, b)
    return back_sub(L.T, y)


def logdet_chol(A):
    """Compute the natural log of the determinant of SPD matrix A."""
    L = np.linalg.cholesky(A)
    return float(2 * np.sum(np.log(np.diag(L))))


def mvn_sample(mu, Sigma, eps):
    """Transform rows of standard-normal draws into Gaussian samples."""
    mu = np.asarray(mu, dtype=float)
    eps = np.asarray(eps, dtype=float)
    L = np.linalg.cholesky(Sigma)

    # Each draw is stored as a row, so multiply by L.T.
    return eps @ L.T + mu