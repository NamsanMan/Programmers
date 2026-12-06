def solution(picks, minerals):
    answer = float("inf")
    costs = [[1, 1, 1], [5, 1, 1], [25, 5, 1]]
    minerals_ecoded = []
    for i in range(len(minerals)):
        if minerals[i] == 'diamond':
            minerals_ecoded.append(0)
        elif minerals[i] == 'iron':
            minerals_ecoded.append(1)
        elif minerals[i] == 'stone':
            minerals_ecoded.append(2)

    def dfs(idx, fatigue):
        nonlocal answer
        if idx >= len(minerals_ecoded) or sum(picks) == 0:   # 광물 끝 또는 곡괭이 끝
            answer = min(answer, fatigue)
            return
        group = minerals_ecoded[idx:idx + 5]                  # 이번에 캘 광물 5개
        for p in range(3):
            if picks[p] == 0:
                continue
            picks[p] -= 1                                     # 곡괭이 p 사용
            dfs(idx + 5, fatigue + sum(costs[p][m] for m in group))
            picks[p] += 1                                     # 되돌리기

    dfs(0, 0)
    return answer