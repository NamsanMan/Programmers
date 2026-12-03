from collections import deque
def solution(rows, columns, queries):
    answer = []
    real_answer = []
    n = 0
    for r in range(rows):
        row = []
        for c in range(columns):
            n += 1
            row.append(n)
        answer.append(row)
    new_answer = [row[:] for row in answer]
    queue = deque(queries)
    while queue:
        r1, c1, r2, c2 = queue.popleft()
        r1, c1, r2, c2 = r1 - 1, c1 - 1, r2 - 1, c2 - 1
        candidates = []
        for c in range(c2, c1, -1):
            new_answer[r1][c] = answer[r1][c - 1]
            candidates.append(new_answer[r1][c])
        for r in range(r2, r1, -1):
            new_answer[r][c2] = answer[r - 1][c2]
            candidates.append(new_answer[r][c2])
        for c in range(c1, c2):
            new_answer[r2][c] = answer[r2][c + 1]
            candidates.append(new_answer[r2][c])
        for r in range(r1, r2):
            new_answer[r][c1] = answer[r + 1][c1]
            candidates.append(new_answer[r][c1])
        
        answer = [row[:] for row in new_answer]
        real_answer.append(min(candidates))

    return real_answer