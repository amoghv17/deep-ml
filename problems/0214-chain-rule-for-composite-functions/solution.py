import numpy as np
import math
def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    """
    Compute derivative of composite functions using chain rule.
    
    Args:
        functions: List of function names (applied right to left)
                  Available: 'square', 'sin', 'exp', 'log'
        x: Point at which to evaluate derivative
    
    Returns:
        Derivative value at x
    
    Example:
        ['sin', 'square'] represents sin(x²)
        ['exp', 'sin', 'square'] represents exp(sin(x²))
    """
    new_x = x
    gradient = 1
    for i in range(len(functions)):
        tmp_func = functions.pop()
        if tmp_func == 'sin':
            gradient *= math.cos(new_x)
            new_x = math.sin(new_x)

        elif tmp_func == 'square':
            gradient *= 2 * new_x
            new_x = new_x**2
        elif tmp_func =='exp':
            gradient *= math.exp(new_x)
            new_x = math.exp(new_x)
        elif tmp_func == 'log':
            gradient *= 1/new_x
            new_x = math.log(new_x)
        else:
            raise ValueError
    return gradient
    pass