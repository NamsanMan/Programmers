import sys
from collections import deque
input = sys.stdin.readline
answer = 0
N, M = map(int, input().split())
# d = 0 : 북, 1 : 동, 2 : 남, 3 : 서
x, y, k = map(int, input().split())
# 0은 청소되지 않은 빈 공간. 1은 벽.
board = [list(map(int, input().split())) for _ in range(N)]
start = (x, y, k)
# 청소된 빈칸은 2로 표기
board[x][y] = 2
queue = deque([start])
while queue:
    r, c, d = queue.popleft()
    # 1번
    if board[r][c] == 0:
        board[r][c] = 2
    # 주변 검사
    no_3_flag = False
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < N and 0 <= nc < M and board[nr][nc] == 0:
            no_3_flag = True
            break
    if d == 0:
        back_move = (1, 0)
        rotate_d = 3
        rotate_move = (0, -1)
    elif d == 1:
        back_move = (0, -1)
        rotate_d = 0
        rotate_move = (-1, 0)
    elif d == 2:
        back_move = (-1, 0)
        rotate_d = 1
        rotate_move = (0, 1)
    elif d == 3:
        back_move = (0, 1)
        rotate_d = 2
        rotate_move = (1, 0)
    # 2번
    if no_3_flag == False:
        nr, nc = r + back_move[0], c + back_move[1]
        if 0 <= nr < N and 0 <= nc < M and (board[nr][nc] == 0 or board[nr][nc] == 2):
            queue.append((nr, nc, d))
        else:
            break
    # 3번
    else:
        nr, nc = r + rotate_move[0], c + rotate_move[1]
        if 0 <= nr < N and 0 <= nc < M and board[nr][nc] == 0:
            queue.append((nr, nc, rotate_d))
        else:
            queue.append((r, c, rotate_d))

for i in range(len(board)):
    for j in range(len(board[0])):
        if board[i][j] == 2:
            answer += 1


print(answer)