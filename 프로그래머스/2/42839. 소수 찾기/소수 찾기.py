def is_prime(n):
    if n == 1 or n == 0:
        return False
    i = 1
    while i * i <= n:
        if i != 1 and n % i == 0:
            return False
        i += 1
    return True

def solution(numbers):
    answer = set()
    visited = [False] * len(numbers)
    def dfs(cur):
        if cur:
            num = int(cur)
            if is_prime(num):
                answer.add(num)
        for i in range(len(numbers)):
            if visited[i]:
                continue
            visited[i] = True
            dfs(cur + numbers[i])
            visited[i] = False
    dfs('')
    return len(answer)