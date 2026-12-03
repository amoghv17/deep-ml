def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    #distance = (b[0] - a[0])
    #distance = ((b[0] - a[0]) **2)**0.5
    #distance = ((b[0] - a[0]) **2 + (b[1] - a[1]) ** 2) ** 0.5
    #distance = ((b[0] - a[0])**2 + (b[1] - a[1])**2 + (b[2] - a[2])**2)**0.5
    #distance = ((b[0] - a[0]) **2 + (b[1] - a[1]) ** 2) ** 0.5
    #distance = ((b[0]-a[0] + b[1]-a[1] + b[2] - a[2]))
    distance = 0

    for i in range(len(a)):
        distance += (b[i] - a[i]) ** 2

    return distance ** 0.5
    return distance
