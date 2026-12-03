def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    a_rows = len(matrix)
    a_cols = len(matrix[0])

    for row in range(a_rows):
        for col in range(a_cols):
            matrix[row][col] = scalar * matrix[row][col]
    
    return matrix
    