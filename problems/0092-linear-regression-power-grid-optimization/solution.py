import math

PI = 3.14159

def power_grid_forecast(consumption_data):
    # 1) Subtract the daily fluctuation (10 * sin(2π * i / 10)) from each data point.
    # 2) Perform linear regression on the detrended data.
    # 3) Predict day 15's base consumption.
    # 4) Add the day 15 fluctuation back.
    # 5) Round, then add a 5% safety margin (rounded up).
    # 6) Return the final integer.
    sum_xy = 0
    sum_x = 0
    sum_y = 0
    sum_x2 = 0 
    n = len(consumption_data)
    for i in range(n):
        day = i+1
        consumption_wo_fluc = consumption_data[i] - (10 * math.sin((2*PI*day)/10))
        sum_xy += day * consumption_wo_fluc
        sum_x += day
        sum_y += consumption_wo_fluc
        sum_x2 += day**2
    slope = (n * sum_xy - (sum_x * sum_y)) / (n * sum_x2 - (sum_x)**2)
    b = (sum_y - slope * sum_x) / n
    base_15 = slope * 15 + b

    pred_15 = base_15 + (10*math.sin((2*PI*15)/10))

    final_15 = math.ceil(1.05 * (pred_15)) 
    return final_15
    pass