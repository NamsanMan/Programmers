import sys
input = sys.stdin.readline

N = int(input())
S_ij = [list(map(int, input().split())) for _ in range(N)]

available = [False] * (N + 1)
score_diff = []

# i는 사람의 index(1 ~ N), s는 현재 선택된 사람의 수
def dfs(idx, s):
    if s == (N // 2):
        # 점수를 계산해 score_diff에 누적
        team_1 = []
        team_2 = []
        sum_1 = 0
        sum_2 = 0
        for x in range(1, N + 1):
            if available[x]:
                team_1.append(x)
            else:
                team_2.append(x)
        for i in team_1:
            for j in team_1:
                if not i == j:
                    sum_1 += S_ij[i - 1][j - 1]
        for i in team_2:
            for j in team_2:
                if not i == j:
                    sum_2 += S_ij[i - 1][j - 1]
        score_diff.append(abs(sum_1 - sum_2))
        return

    for c in range(idx, N + 1):
        if available[c] == False:
            available[c] = True
            dfs(c, s + 1)
            available[c] = False

dfs(1, 0)

print(min(score_diff))