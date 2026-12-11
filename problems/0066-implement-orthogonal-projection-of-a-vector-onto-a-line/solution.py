
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    
    projection = []
    length = len(v)
    numerator = 0
    denominator = 0
    total = 0
    for i in range(length):
        numerator = v[i] * L[i]
        total += numerator
        denominator += L[i] **2
    scale = total/denominator
    for value in L:
        projection.append(round(scale * value, 3))
    return projection 
    pass
