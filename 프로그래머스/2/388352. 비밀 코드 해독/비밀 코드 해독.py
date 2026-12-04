from collections import deque
def solution(n, q, ans):
    answer = 0
    candidates = []
    def make(arr, idx):
        if len(arr) == 5:
            candidates.append(arr[:])
            return
        for i in range(idx, n):
            arr.append(i + 1)
            make(arr, i + 1)
            arr.pop()
    make([], 0)
    for password in candidates:
        next_flag = False
        for i in range(len(q)):
            cnt = 0
            queue = deque(q[i])
            while queue:
                x = queue.popleft()
                if x in password:
                    cnt += 1
            if cnt != ans[i]:
                next_flag = True
                break
        if next_flag:
            continue
        answer += 1
    return answer