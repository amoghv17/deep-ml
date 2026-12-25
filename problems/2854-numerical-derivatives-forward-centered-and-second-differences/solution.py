import math


def first_derivative(f, x, dx, method="centered"):
    """Forward or centered difference estimate of f'(x), as an unrounded float."""
    if dx <=0:
        raise ValueError("dx has be togreater than 0")
    if method != "centered" and method != "forward":
        raise ValueError("METHOD has to be either centered or forward")
    df1 = 0
    if method =="forward":
        df1 = (f(x+dx) - f(x))/(dx)
    else:
        df1 = (f(x+dx) - f(x-dx))/(2*dx)
    
    return df1
    
    pass


def second_derivative(f, x, dx, method="centered"):
    """Forward (two steps right) or centered estimate of f''(x), as an unrounded float."""
    if dx <=0:
        raise ValueError("dx has be togreater than 0")
    if method != "centered" and method != "forward":
        raise ValueError("METHOD has to be either centered or forward")
    
    ddf2 = 0

    if method == "forward":
        ddf2 = (f(x+2*dx) - (2*f(x+dx)) + f(x))/(dx*dx)
    else:
        ddf2 = (f(x+dx) - 2*f(x) + f(x-dx))/(dx*dx)
    
    return ddf2
    pass


def observed_order(f, x, exact, dx, method="centered", derivative=1):
    """log2 of the error ratio between steps dx and dx/2, rounded to 2 decimals; None if the method is exact."""
    if derivative != 1 and derivative != 2:
        raise ValueError("derivative must be 1 or 2")

    if derivative == 1:
        estimate1 = first_derivative(f, x, dx, method)
        estimate2 = first_derivative(f, x, dx / 2, method)
    else:
        estimate1 = second_derivative(f, x, dx, method)
        estimate2 = second_derivative(f, x, dx / 2, method)

    e1 = abs(estimate1 - exact)
    e2 = abs(estimate2 - exact)

    if e1 < 1e-9 or e2 < 1e-9:
        return None

    return round(math.log2(e1 / e2), 2)
        

    pass
