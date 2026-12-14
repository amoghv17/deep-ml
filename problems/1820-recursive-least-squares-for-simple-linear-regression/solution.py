import numpy as np

def online_simple_regression(xs, ys):
    # return (N, 2) array of (w0, w1) after each point
    count = 0.0
    mean_x = 0.0
    mean_y = 0.0
    sum_xx = 0.0
    sum_xy = 0.0
    output = []
    for x, y in zip(xs, ys):
        count += 1
        dx = x - mean_x
        dy = y - mean_y
        mean_x += dx/count
        mean_y += dy/count
        sum_xx += dx*(x - mean_x)
        sum_xy += dx*(y - mean_y)
        if sum_xx == 0:
            w1 = 0
        else:
            w1 = sum_xy / sum_xx  
        
        w0 = mean_y - w1 * mean_x
        output.append([w0, w1])
    return np.array(output)
    pass
