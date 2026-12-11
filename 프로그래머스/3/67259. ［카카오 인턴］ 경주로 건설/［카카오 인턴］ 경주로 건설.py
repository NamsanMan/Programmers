import heapq
def solution(board):
    N = len(board)
    INF = float("inf")
    # 직선 하나에 100원, 코너 하나에 500원
    dist = [[[INF] * 4 for _ in range(N)] for _ in range(N)]
    heap = []
    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]
    for d in range(4):
        dist[0][0][d] = 0
        heapq.heappush(heap, (0, 0, 0, d))

    while heap:
        cost, r, c, d = heapq.heappop(heap)     # cost가 항상 앞에와야됨
        if cost > dist[r][c][d]:
            continue
        for nd in range(4):
            nr, nc = r + dr[nd], c + dc[nd]
            if 0 <= nr < N and 0 <= nc < N and board[nr][nc] == 0:
                if nd == d:
                    new_cost = cost + 100
                else:
                    new_cost = cost + 600
                if new_cost < dist[nr][nc][nd]:
                    dist[nr][nc][nd] = new_cost
                    heapq.heappush(heap, (new_cost, nr, nc, nd))

    return min(dist[N - 1][N - 1])