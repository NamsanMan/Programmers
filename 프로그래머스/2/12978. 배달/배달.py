import heapq
def solution(N, road, K):
    graph = [[] for _ in range(N + 1)]
    for x, y, c in road:
        graph[x].append((y, c))
        graph[y].append((x, c))
        
    INF = float('inf')
    dist = [INF] * (N + 1)
    dist[1] = 0     # 시작 노드 등록
    heap = [(0, 1)]
    while heap:
        cost, node = heapq.heappop(heap)
        if cost > dist[node]:   # cost가 해당 노드를 가는데 더 크다면 해당 길은 무시
            continue
        for nxt, w in graph[node]:  # 현재 node에서 다음 노드로 뻗어나감
            new_cost = cost + w
            if new_cost < dist[nxt]:
                dist[nxt] = new_cost
                heapq.heappush(heap, (new_cost, nxt))
            

    return sum(1 for d in dist if d <= K)