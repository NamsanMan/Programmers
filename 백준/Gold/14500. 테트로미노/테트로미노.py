import sys
input = sys.stdin.readline
N, M = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]

answer = 0

# 5가지 블록에서 각각 블록의 경우를 변화량 기준으로 정리함.
block = [[(0, 0), (0, 1), (0, 2), (0, 3)], [(0, 0), (1, 0), (2, 0), (3, 0)],  # 긴 작대기
         [(0, 0), (0, 1), (1, 0), (1, 1)],    # 네모
         [(0, 0), (1, 0), (2, 0), (2, 1)], [(0, 0), (0, 1), (0, 2), (1, 0)], [(0, 0), (0, 1), (1, 1), (2, 1)], [(0, 0), (0, 1), (0, 2), (-1, 2)], # 총
         [(0, 0), (1, 0), (2, 0), (2, -1)], [(0, 0), (1, 0), (1, 1), (1, 2)], [(0, 0), (0, 1), (1, 0), (2, 0)], [(0, 0), (0, 1), (0, 2), (1, 2)], # 총(대칭)
         [(0, 0), (1, 0), (1, 1), (2, 1)], [(0, 0), (0, 1), (-1, 1), (-1, 2)],    # 번개
         [(0, 0), (1, 0), (1, -1), (2, -1)], [(0, 0), (0, 1), (1, 1), (1, 2)],    # 번개(대칭)
         [(0, 0), (0, 1), (1, 1), (0, 2)], [(0, 0), (1, 0), (1, -1), (2, 0)], [(0, 0), (0, 1), (-1, 1), (0, 2)], [(0, 0), (1, 0), (1, 1), (2, 0)]  # ㅜ
         ]

for r in range(N):
    for c in range(M):
        for i in range(len(block)):
            summation = 0
            skip_flag = False
            for dr, dc in block[i]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < N and 0 <= nc < M:
                    summation += board[nr][nc]
                else:
                    skip_flag = True
                    break
            if not skip_flag:
                answer = max(answer, summation)

print(answer)