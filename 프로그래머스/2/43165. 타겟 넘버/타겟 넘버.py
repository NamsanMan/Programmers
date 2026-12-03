def solution(numbers, target):
    answer = 0
    def dfs(idx, summation):
        nonlocal answer
        if idx == len(numbers) - 1:
            if summation == target:
                answer += 1
                return
            else:
                return
        dfs(idx + 1, summation + numbers[idx + 1])
        dfs(idx + 1, summation - numbers[idx + 1])
    dfs(0, numbers[0])
    dfs(0, -numbers[0])
        
        
    return answer