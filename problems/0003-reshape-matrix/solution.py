import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    reshape_matrix = []
    r = len(a)
    c = len(a[0])

    if (new_shape[0] * new_shape[1] != r * c):
        return []
    
    else:
        flatten = []
        for i in range(r):
            for j in range(c):
                flatten.append(a[i][j])

        for i in range(new_shape[0]):
            row = []
            for j in range(new_shape[1]):
                row.append(flatten[i*new_shape[1] + j])

            reshape_matrix.append(row) 


    return reshape_matrix