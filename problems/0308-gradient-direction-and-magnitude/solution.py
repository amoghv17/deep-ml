import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here
    tmp = 0
    magnit = 0
    direct = []
    descent = [] 
    for i in range(len(gradient)):
        tmp += gradient[i]**2
    magnit = tmp**0.5
    if magnit == 0.0:
        for i in range(len(gradient)):
            direct.append(0.0)
            descent.append(0.0)
        return {'magnitude': magnit, 'direction': direct, 'descent_direction':descent}
    for i in range(len(gradient)):
        direct.append(gradient[i]/magnit)
        descent.append(-1* direct[i])
    #print(tmp)
    output = {'magnitude': magnit, 'direction': direct, 'descent_direction':descent}
    return output
    pass