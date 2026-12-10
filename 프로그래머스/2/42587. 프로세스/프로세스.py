from collections import deque
def solution(priorities, location):
    answer = 0
    queue = deque()
    stack = []
    for i in range(len(priorities)):
        queue.append([priorities[i], i])
    while queue:
        prior, idx = queue.popleft()
        flag = False
        for i in range(len(queue)):
            if queue[i][0] > prior:
                queue.append([prior, idx])
                flag = True
                break
        if not flag:
            stack.append([prior, idx])

    for i in range(len(stack)):
        if stack[i][1] == location:
            return i + 1