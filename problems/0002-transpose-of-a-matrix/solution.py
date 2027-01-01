def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    m = len(a)
    n = len(a[0])
    
    ans  = []
    for i in range(n):
        result = []
        for j in range(m):
            result.append(a[j][i])

        ans.append(result)

    return ans

        
