import sys
input = sys.stdin.readline
from collections import deque
N = int(input())
K = int(input())
apple_location = [list(map(int, input().split())) for _ in range(K)]
board = [[0] * N for _ in range(N)]
for i in range(len(apple_location)):
    board[apple_location[i][0] - 1][apple_location[i][1] - 1] = 1
L = int(input())
# 전환 타이밍 [(시간1, 방향1), (시간2, 방향2), ...]
turns = deque()
for _ in range(L):
    x, c = input().split()
    turns.append((int(x), c))
time = 0
# 뱀의 길이를 포함한 위치를 좌표로 저장. 앞 인덱스가 꼬리
snake = deque([(0, 0)])
# 뱀의 방향. 0: 동, 1: 남, 2: 서, 3: 북
d = [(0, 1), (1, 0), (0, -1), (-1, 0)]
snake_d = 0
while 1:
    time += 1
    r, c = snake[-1][0], snake[-1][1]
    # 방향 전환
    if turns and time == turns[0][0] + 1:
        t, change = turns.popleft()
        if change == 'D':
            if snake_d == 3:
                snake_d = 0
            else:
                snake_d += 1
        elif change == 'L':
            if snake_d == 0:
                snake_d = 3
            else:
                snake_d -= 1
        nr, nc = r + d[snake_d][0], c + d[snake_d][1]
        # 다음 칸이 사과가 없고 진행 가능한 경우
        if 0 <= nr < N and 0 <= nc < N and board[nr][nc] == 0 and (nr, nc) not in snake:
            snake.popleft()
            snake.append((nr, nc))
        # 다음 칸이 사과가 있는 경우
        elif 0 <= nr < N and 0 <= nc < N and board[nr][nc] == 1 and (nr, nc) not in snake:
            snake.append((nr, nc))
            board[nr][nc] = 0
        # 진행이 안돼서 게임이 끝나는 경우(벽에 닿음)
        elif not(0 <= nr < N and 0 <= nc < N):
            break
        # 벽에 닿는건 아닌데, 다음 칸에 사과가 없고, 몸에 닿는 경우
        elif board[nr][nc] == 0 and ((nr, nc) in snake):
            break
        # 벽에 닿는건 아닌데, 다음 칸에 사과가 있고, 몸에 닿는 경우
        elif board[nr][nc] == 1 and ((nr, nc) in snake):
            break
    else:
        nr, nc = r + d[snake_d][0], c + d[snake_d][1]
        # 다음 칸이 사과가 없고 진행 가능한 경우
        if 0 <= nr < N and 0 <= nc < N and board[nr][nc] == 0 and (nr, nc) not in snake:
            snake.popleft()
            snake.append((nr, nc))
        # 다음 칸이 사과가 있는 경우
        elif 0 <= nr < N and 0 <= nc < N and board[nr][nc] == 1 and (nr, nc) not in snake:
            snake.append((nr, nc))
            board[nr][nc] = 0
        # 진행이 안돼서 게임이 끝나는 경우(벽에 닿음)
        elif not(0 <= nr < N and 0 <= nc < N):
            break
        # 벽에 닿는건 아닌데, 다음 칸에 사과가 없고, 몸에 닿는 경우
        elif board[nr][nc] == 0 and ((nr, nc) in snake):
            break
        # 벽에 닿는건 아닌데, 다음 칸에 사과가 있고, 몸에 닿는 경우
        elif board[nr][nc] == 1 and ((nr, nc) in snake):
            break

print(time)