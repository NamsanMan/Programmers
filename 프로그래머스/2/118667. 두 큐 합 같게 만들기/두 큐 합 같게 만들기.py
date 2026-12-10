from collections import deque
def solution(queue1, queue2):
    answer = 0
    q1 = deque(queue1)
    q2 = deque(queue2)
    sum1 = sum(q1)
    sum2 = sum(q2)
    goal_point = (sum1 + sum2) // 2
    while q1 and q2 and (answer <= 3 * len(queue1)):
        if sum1 > sum2:
            n1 = q1.popleft()
            sum1 -= n1
            sum2 += n1
            q2.append(n1)
            answer += 1
        elif sum1 < sum2:
            n2 = q2.popleft()
            sum2 -= n2
            sum1 += n2
            q1.append(n2)
            answer += 1
        elif sum1 == sum2:
            return answer
    return -1