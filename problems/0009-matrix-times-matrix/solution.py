def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b):
        return -1
    c = []
    for row in range(len(a)):
        row_c = []
        
        for col in range(len(b[0])):
            total = 0
            for i in range(len(a[0])):
                total += a[row][i] * b[i][col]
            row_c.append(total)
        c.append(row_c)
    return c