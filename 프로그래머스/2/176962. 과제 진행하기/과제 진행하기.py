from collections import deque
def solution(plans):
    answer = []
    plans = sorted(plans, key = lambda x: x[1])
    schedule = []
    for i in range(len(plans)):
        row = []
        row.append(plans[i][0])
        row.append(int(plans[i][1].split(':')[0]) * 60 + int(plans[i][1].split(':')[1]))
        row.append(int(plans[i][2]))
        schedule.append(row)
    stack = []
    queue = deque(schedule)
    for t in range(24 * 60):
        if stack and stack[-1][2] == 0:
            answer.append(stack.pop()[0])
        if stack and stack[-1][2] != 0:
            stack[-1][2] -= 1
        if queue and t == queue[0][1]:
            if stack and stack[-1][2] == 0:
                answer.append(stack.pop()[0])
            stack.append(queue.popleft())
    while stack:
        answer.append(stack.pop()[0])
    return answer