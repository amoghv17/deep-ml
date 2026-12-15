import numpy as np
import math
def compute_partial_derivatives(func_name: str, point: tuple[float, ...]) -> tuple[float, ...]:
    """
    Compute partial derivatives of multivariable functions.
    
    Args:
        func_name: Function identifier
            'poly2d': f(x,y) = x²y + xy²
            'exp_sum': f(x,y) = e^(x+y)
            'product_sin': f(x,y) = x·sin(y)
            'poly3d': f(x,y,z) = x²y + yz²
            'squared_error': f(x,y) = (x-y)²
        point: Point (x, y) or (x, y, z) at which to evaluate
    
    Returns:
        Tuple of partial derivatives (∂f/∂x, ∂f/∂y, ...) at point
    """
    # Your code here
    x = point[0]
    y = point[1]
    d_dx = 1
    d_dy = 1 
    d_dz = 1
    if func_name == 'poly2d':
        #p_d = (x**2)*y + x*(y**2)
        d_dx = 2*x*y + y**2
        d_dy = x**2 + 2*x*y
        return (d_dx, d_dy)
    elif func_name == 'exp_sum':
        #p_d == math.exp(x+y)
        d_dx = math.exp(x+y)
        d_dy = math.exp(x+y)
        return (d_dx, d_dy)
    elif func_name == 'product_sin':
        #p_d = x * math.sin(y)
        d_dx = math.sin(y)
        d_dy = x * math.cos(y)
        return (d_dx, d_dy)
    elif func_name == 'poly3d':
        #p_d = (x**2)*y + y*(z**2)
        z = point[2]
        d_dx = 2*x*y
        d_dy = x**2 + z **2
        d_dz = 2*z*y
        return (d_dx, d_dy, d_dz)
    elif func_name == 'squared_error':
        #p_d = (x-y)**2
        d_dx = 2*(x-y)
        d_dy = -2 * (x-y)
        return (d_dx, d_dy)
    
