def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    means = []
    r = len(matrix)
    c = len(matrix[0])

    if (mode == 'column'):
        for j in range(c):
            result = 0.0
            for i in range(r):
                result += matrix[i][j]
            result /= r
            means.append(result)

    else :
        for i in range(r):
            result = 0.0
            for j in range(c):
                result += matrix[i][j]
            result /= c
            means.append(result)

    return means