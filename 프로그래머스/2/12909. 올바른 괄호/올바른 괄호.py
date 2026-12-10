from collections import deque
def solution(s):
    s_list = []
    for i in range(len(s)):
        s_list.append(s[i])
    queue = deque(s_list)
    stack = [queue.popleft()]
    if stack[0] == ')':
        return False
    while queue:
        x = queue.popleft()
        if stack and (x == ')' and stack[-1] == '('):
            stack.pop()
        else:
            stack.append(x)
    if stack:
        return False
    else:
        return True