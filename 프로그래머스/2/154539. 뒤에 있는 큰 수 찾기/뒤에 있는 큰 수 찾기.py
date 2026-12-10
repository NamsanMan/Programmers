from collections import deque
def solution(numbers):
    answer = [-1] * len(numbers)
    queue = deque()
    stack = []
    for i in range(len(numbers)):
        queue.append([numbers[i], i])
    while queue:
        n, idx = queue.popleft()
        if not stack:
            stack.append([n, idx])
            continue
        while stack:
            if n > stack[-1][0]:
                n2, idx2 = stack.pop()
                answer[idx2] = n
            else:
                break
        stack.append([n, idx])
        
    return answer