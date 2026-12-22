import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
# [+, -, *, /]
cal = list(map(int, input().split()))

answer = []
def dfs(i, num):
    if i == N - 1:
        answer.append(num)
        return
    for c in range(len(cal)):
        if cal[c] > 0:
            if c == 0:
                # +의 경우
                cal[c] -= 1
                dfs(i + 1, num + A[i + 1])
                cal[c] += 1
            elif c == 1:
                # -의 경우
                cal[c] -= 1
                dfs(i + 1, num - A[i + 1])
                cal[c] += 1
            elif c == 2:
                # *의 경우
                cal[c] -= 1
                dfs(i + 1, num * A[i + 1])
                cal[c] += 1
            elif c == 3:
                # /의 경우
                if num >= 0:
                    cal[c] -= 1
                    dfs(i + 1, num // A[i + 1])
                    cal[c] += 1
                else:
                    cal[c] -= 1
                    dfs(i + 1, ((num * -1) // A[i + 1]) * -1)
                    cal[c] += 1

dfs(0, A[0])
print(max(answer))
print(min(answer))