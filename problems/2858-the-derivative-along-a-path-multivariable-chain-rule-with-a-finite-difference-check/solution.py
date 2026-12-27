import math


def path_derivative(grad_f, x, dx, y, dy, t):
    """[f_x * x'(t), f_y * y'(t), their sum] at the point (x(t), y(t)), each rounded to 4 decimals."""
    x_val = x(t)
    y_val = y(t)

    f_x, f_y = grad_f(x_val, y_val)
    term_x = f_x * dx(t)
    term_y = f_y * dy(t)
    total = term_x + term_y

    return [round(float(term_x), 4), round(float(term_y), 4), round(float(total), 4)]
    pass


def numeric_path_derivative(f, x, y, t, h=1e-5):
    """Centered finite difference of g(t) = f(x(t), y(t)), rounded to 4 decimals."""
    if h <= 0:
        raise ValueError("h needs to be > 0")
    denom = 2 * h
    g_plus = f(x(t+h), y(t+h))
    g_minus = f(x(t-h), y(t-h))
    numer = g_plus - g_minus
    centered_derivative = numer/denom
    return round(float(centered_derivative), 4)
    pass


def chain_rule_check(f, grad_f, x, dx, y, dy, ts, h=1e-5, tol=1e-3):
    """(max_gap, passed): the largest |chain rule - finite difference| over ts, and whether it is <= tol."""
    if len(ts) == 0:
        raise ValueError("ts must not be empty")

    gaps = []

    for t in ts:
        # The total is the third value returned by path_derivative.
        total = path_derivative(grad_f, x, dx, y, dy, t)[2]
        numeric = numeric_path_derivative(f, x, y, t, h)

        gaps.append(abs(total - numeric))

    max_gap = round(max(gaps), 4)
    passed = max_gap <= tol

    return max_gap, passed
    pass
