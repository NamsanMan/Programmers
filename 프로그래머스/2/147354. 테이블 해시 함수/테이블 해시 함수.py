def solution(data, col, row_begin, row_end):
    answer = 0
    col = col - 1
    row_begin = row_begin - 1
    row_end = row_end - 1
    data.sort(key = lambda x: (x[col], -x[0]))
    S = []
    for i in range(len(data)):
        if row_begin <= i <= row_end:
            S.append(0)
    
    for i in range(len(data)):
        if row_begin <= i <= row_end:
            for j in range(len(data[i])):
                S[i - row_begin] += data[i][j] % (i + 1)
    for i in range(len(S)):
        answer ^= S[i] 
    return answer