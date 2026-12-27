def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    mean = 0
    count = 0
    for i in range(len(values)):
        mean += values[i]
        count += 1 
    return mean/count
    pass
    