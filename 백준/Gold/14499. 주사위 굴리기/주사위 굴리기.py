import sys
from collections import deque
input = sys.stdin.readline

answer = []
N, M, x, y, K = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
commands = list(map(int, input().split()))

move = [(0, 0), (0, 1), (0, -1), (-1, 0), (1, 0)]
# 갱신된 board와 주사위의 map이 필요 (주사위 map을 어떤 형식을 이용하냐가 핵심)
dice = {
    'up': 0,
    'down': 0,
    'front': 0,
    'back': 0,
    'left': 0,
    'right': 0
}
location = (x, y)
queue = deque(commands)
while queue:
    d = queue.popleft()
    r, c = location[0], location[1]
    dr, dc = move[d][0], move[d][1]
    nr, nc = r + dr, c + dc
    # 바깥으로 이동하려고 하면 해당 명령 무시하며, 출력도 안함
    if not(0 <= nr < N and 0 <= nc < M):
        continue
    location = (nr, nc)
    # 이동할 칸이 0인지 아닌지 검사
    if board[nr][nc] == 0:
        # 남쪽으로 이동할때 주사위의 변화
        if d == 4:
            new_up, new_down, new_front, new_back = dice['back'], dice['front'], dice['up'], dice['down']
            dice['up'], dice['down'], dice['front'], dice['back'] = new_up, new_down, new_front, new_back
            answer.append(dice['up'])
            board[nr][nc] = dice['down']
        # 북쪽
        elif d == 3:
            new_up, new_down, new_front, new_back = dice['front'], dice['back'], dice['down'], dice['up']
            dice['up'], dice['down'], dice['front'], dice['back'] = new_up, new_down, new_front, new_back
            answer.append(dice['up'])
            board[nr][nc] = dice['down']
        # 동쪽
        elif d == 1:
            new_up, new_right, new_down, new_left = dice['left'], dice['up'], dice['right'], dice['down']
            dice['up'], dice['right'], dice['down'], dice['left'] = new_up, new_right, new_down, new_left
            answer.append(dice['up'])
            board[nr][nc] = dice['down']
        # 서쪽
        elif d == 2:
            new_up, new_right, new_down, new_left = dice['right'], dice['down'], dice['left'], dice['up']
            dice['up'], dice['right'], dice['down'], dice['left'] = new_up, new_right, new_down, new_left
            answer.append(dice['up'])
            board[nr][nc] = dice['down']
    else:
        # 남쪽으로 이동할때 주사위의 변화
        if d == 4:
            new_up, new_down, new_front, new_back = dice['back'], board[nr][nc], dice['up'], dice['down']
            dice['up'], dice['down'], dice['front'], dice['back'] = new_up, new_down, new_front, new_back
            answer.append(dice['up'])
            board[nr][nc] = 0
        # 북쪽
        elif d == 3:
            new_up, new_down, new_front, new_back = dice['front'], board[nr][nc], dice['down'], dice['up']
            dice['up'], dice['down'], dice['front'], dice['back'] = new_up, new_down, new_front, new_back
            answer.append(dice['up'])
            board[nr][nc] = 0
        # 동쪽
        elif d == 1:
            new_up, new_right, new_down, new_left = dice['left'], dice['up'], board[nr][nc], dice['down']
            dice['up'], dice['right'], dice['down'], dice['left'] = new_up, new_right, new_down, new_left
            answer.append(dice['up'])
            board[nr][nc] = 0
        # 서쪽
        elif d == 2:
            new_up, new_right, new_down, new_left = dice['right'], dice['down'], board[nr][nc], dice['up']
            dice['up'], dice['right'], dice['down'], dice['left'] = new_up, new_right, new_down, new_left
            answer.append(dice['up'])
            board[nr][nc] = 0


for n in answer:
    print(n)