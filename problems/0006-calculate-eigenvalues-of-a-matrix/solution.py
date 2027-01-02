import math
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    eigenvalues = []
    det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    trace = matrix[0][0] + matrix[1][1]

    eigenvalues.append((trace + math.sqrt(trace * trace - 4 * det))/ 2.0)
    eigenvalues.append((trace - math.sqrt(trace * trace - 4 * det))/ 2.0)
    
    return eigenvalues