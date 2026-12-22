import sys
input = sys.stdin.readline

N = int(input())
TP = [list(map(int, input().split())) for _ in range(N)]

days = [False] * (N + 1)
answer = []

def dfs(d, money):
    if d > N:
        answer.append(money)
        return
    if days[d] == False:
        if d + TP[d - 1][0] <= N + 1:
            days[d : d + TP[d - 1][0]] = [True] * TP[d - 1][0]
            money += TP[d - 1][1]
            dfs(d + 1, money)
            days[d: d + TP[d - 1][0]] = [False] * TP[d - 1][0]
            money -= TP[d - 1][1]
            dfs(d + 1, money)
        else:
            dfs(d + 1, money)
    else:
        dfs(d + 1, money)



dfs(1, 0)
print(max(answer))