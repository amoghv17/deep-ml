def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    a_rows = len(matrix)
    a_cols = len(matrix[0])
    #print(a_rows)
    
    #print(a_cols)
    pass
    if mode != 'row' and mode != 'column':
        return -1
    means = []
    
    if mode == 'row':
        for row in range(a_rows):
                total = sum(matrix[row])
                means.append(total / a_cols)
    if mode =='column':
        for col in range(a_cols):
            total = 0
            for row in range(a_rows):
                total += matrix[row][col]
            means.append(total / a_rows)
    
    return means