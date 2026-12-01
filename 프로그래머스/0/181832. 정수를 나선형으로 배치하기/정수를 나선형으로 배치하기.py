from collections import deque
def solution(n):
    answer = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(-1)
        answer.append(row)
    number = 1
    answer[0][0] = number
    queue = deque([(0, 0, 1)])      # 3번 column은 방향을 나타냄. 1은 오른쪽, 2는 아래, 3은 왼쪽, 4는 위
    while queue and number < n * n:
        r, c, d = queue.popleft()
        if d == 1:
            # 방향전환 판단
            if c + 1 < n and answer[r][c + 1] == -1:       # 필요없을때
                number += 1
                answer[r][c + 1] = number
                queue.append((r, c + 1, 1))
            elif (c == n - 1 or answer[r][c + 1] != -1) and answer[r + 1][c] == -1:
                number += 1
                answer[r + 1][c] = number
                queue.append((r + 1, c, 2))
        elif d == 2:
            # 방향전환 판단
            if r + 1 < n and answer[r + 1][c] == -1:       # 필요없을때
                number += 1
                answer[r + 1][c] = number
                queue.append((r + 1, c, 2))
            elif (r == n - 1 or answer[r + 1][c] != -1) and answer[r][c - 1] == -1:
                number += 1
                answer[r][c - 1] = number
                queue.append((r, c - 1, 3))
        elif d == 3:
            # 방향전환 판단
            if c - 1 >= 0 and answer[r][c - 1] == -1:       # 필요없을때
                number += 1
                answer[r][c - 1] = number
                queue.append((r, c - 1, 3))
            elif (c == 0 or answer[r][c - 1] != -1) and answer[r - 1][c] == -1:
                number += 1
                answer[r - 1][c] = number
                queue.append((r - 1, c, 4))
        elif d == 4:
            # 방향전환 판단
            if answer[r - 1][c] == -1:       # 필요없을때
                number += 1
                answer[r - 1][c] = number
                queue.append((r - 1, c, 4))
            elif (answer[r - 1][c] != -1 and answer[r][c + 1] == -1):
                number += 1
                answer[r][c + 1] = number
                queue.append((r, c + 1, 1))

    
    return answer