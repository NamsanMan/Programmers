import sys
from collections import deque
input = sys.stdin.readline

N, M = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
answer = 0

candidates = []     # 벽 3개가 놓이는 모든 경우의 수를 저장
empty = []
for r in range(N):
    for c in range(M):
        if board[r][c] == 0:
            empty.append((r, c))
for a in range(len(empty)):
    for b in range(a + 1, len(empty)):
        for c in range(b + 1, len(empty)):
            exp = [row[:] for row in board]
            exp[empty[a][0]][empty[a][1]] = 1
            exp[empty[b][0]][empty[b][1]] = 1
            exp[empty[c][0]][empty[c][1]] = 1
            candidates.append(exp)

# 각 후보를 돌며 최대 안전지대 개수를 저장
for n in range(len(candidates)):
    # 현재 보드
    current_board = candidates[n]
    virus = []
    visited = [[False] * M for _ in range(N)]
    for i in range(N):
        for j in range(M):
            if current_board[i][j] == 2:
                virus.append((i, j))
                visited[i][j] = True
    queue = deque(virus)
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < N and 0 <= nc < M and visited[nr][nc] == False and current_board[nr][nc] == 0:
                visited[nr][nc] = True
                current_board[nr][nc] = 2
                queue.append((nr, nc))
    secured = 0
    for r in range(N):
        for c in range(M):
            if current_board[r][c] == 0:
                secured += 1
    answer = max(answer, secured)

print(answer)