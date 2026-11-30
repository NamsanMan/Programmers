from collections import deque
def solution(places):
    answer = [1] * len(places)
    idx = -1
    for room in places:
        idx += 1
        H, W = 5, 5
        costs = [[-1] * W for _ in range(H)]      # 각 P에서 가장 가까운 P와의 거리를 저장
        for i in range(H):
            for j in range(W):
                if room[i][j] == 'P':
                    # 가장 가까운 P까지 dfs 진행
                    visited = [[False] * W for _ in range(H)]
                    visited[i][j] = True
                    candidates = []
                    def dfs(r, c, n):
                        if room[r][c] == 'P' and n != 0:
                            candidates.append(n)
                            return
                        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < H and 0 <= nc < W and visited[nr][nc] == False:
                                visited[nr][nc] = True
                                if room[nr][nc] == 'O':
                                    dfs(nr, nc, n + 1)
                                    visited[nr][nc] = False
                                elif room[nr][nc] == 'P':
                                    dfs(nr, nc, n + 1)
                                    visited[nr][nc] = False
                                elif room[nr][nc] == 'X':
                                    dfs(nr, nc, n + 2)
                                    visited[nr][nc] = False
                    dfs(i, j, 0)
                    if candidates:
                        costs[i][j] = min(candidates)
                    else:
                        costs[i][j] = -1
        for i in range(H):
            for j in range(W):
                if 0 <= costs[i][j] < 3:
                    answer[idx] = 0
                                
        
    print(answer)
    return answer