from collections import deque
def solution(n):
    answer = []
    triangle = []
    for i in range(n):
        row = []
        for j in range(i + 1):
            row.append(-1)
        triangle.append(row)
    
    number = 1
    triangle[0][0] = number
    queue = deque([(0, 0, 1)])      # (row좌표, column좌표, 방향). 방향 1은 아래, 2는 오른쪽, 3은 대각선 위
    while queue and n > 1:
        r, c, d = queue.popleft()
        number += 1
        if d == 1:
            if r + 1 < n and triangle[r + 1][c] == -1:
                triangle[r + 1][c] = number
                queue.append((r + 1, c, 1))
            elif (r + 1 == n or triangle[r + 1][c] != -1) and triangle[r][c + 1] == -1:
                triangle[r][c + 1] = number
                queue.append((r, c + 1, 2))
        elif d == 2:
            if c + 1 < n - (n - (r + 1)) and triangle[r][c + 1] == -1:
                triangle[r][c + 1] = number
                queue.append((r, c + 1, 2))
            elif (c + 1 == n - (n - (r + 1)) or triangle[r][c + 1] != -1) and triangle[r - 1][c - 1] == -1:
                triangle[r - 1][c - 1] = number
                queue.append((r - 1, c - 1, 3)) 
        elif d == 3:
            if 0 < r - 1 and 0 < c - 1 and triangle[r - 1][c - 1] == -1:
                triangle[r - 1][c - 1] = number
                queue.append((r - 1, c - 1, 3))
            elif triangle[r - 1][c - 1] != -1 and triangle[r + 1][c] == -1:
                triangle[r + 1][c] = number
                queue.append((r + 1, c, 1))

    for i in range(len(triangle)):
        for j in range(len(triangle[i])):
            answer.append(triangle[i][j])
    
    return answer