from collections import deque
def solution(s):
    answer = 0
    queue = deque()
    for i in range(len(s)):
        queue.append(s[i])
    stack = []
    while queue:
        x = queue.popleft()
        if not stack:
            stack.append(x)
        elif stack[-1] == x:
            stack.pop()
        else:
            stack.append(x)

    if stack:
        return 0
    else:
        return 1