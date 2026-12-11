import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    x = np.array(X)
    x_t = x.T
    xt_x = x_t @ x
    x_inv = np.linalg.inv(xt_x)
    theta = x_inv @ x_t @ y
    return theta