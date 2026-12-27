import numpy as np

def conjugate_gradient(A, b, n, x0=None, tol=1e-8):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)

    if x0 is None:
        x = np.zeros_like(b)
    else:
        x = np.array(x0, dtype=float, copy=True)

    # Residual: how far Ax is from b.
    r = b - A @ x
    p = r.copy()
    residual_squared = r @ r

    for _ in range(n):
        if np.sqrt(residual_squared) < tol:
            break

        Ap = A @ p
        alpha = residual_squared / (p @ Ap)

        x = x + alpha * p
        r = r - alpha * Ap

        new_residual_squared = r @ r

        if np.sqrt(new_residual_squared) < tol:
            break

        beta = new_residual_squared / residual_squared
        p = r + beta * p
        residual_squared = new_residual_squared

    return x