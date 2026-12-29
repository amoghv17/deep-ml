def step(position, slope, step_size):
    # position: where you stand, a number on a line
    # slope: how steeply the ground rises to the right here
    # step_size: how bold your steps are
    # return where your next step should land
   
    if slope > 0:
        return (position - (step_size*slope))
    elif slope < 0:
        return (position - (slope * step_size)) 
    else:
        return position
    pass
