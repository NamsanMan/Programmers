def solution(n):
    answer = 0
    visited = [[0] * n for _ in range(n)]
    def dfs(idx):
        nonlocal answer
        if idx == n:
            answer += 1
            return
        for c in range(n):
            if visited[idx][c] == 0:
                for r in range(idx, n):
                    d = r - idx
                    visited[r][c] += 1
                    if c + d < n:
                        visited[r][c + d] += 1
                    if 0 <= c - d:
                        visited[r][c - d] += 1
                dfs(idx + 1)
                for r in range(idx, n):
                    d = r - idx
                    visited[r][c] -= 1
                    if c + d < n:
                        visited[r][c + d] -= 1
                    if 0 <= c - d:
                        visited[r][c - d] -= 1
                
    dfs(0)
    return answer