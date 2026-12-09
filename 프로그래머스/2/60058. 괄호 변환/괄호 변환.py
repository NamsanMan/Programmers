from collections import deque
def is_right(s):
    queue = deque()
    for i in range(len(s)):
        queue.append(s[i])
    stack = [queue.popleft()]
    if stack[0] == ')':
        return False
    else:
        while queue:
            q = queue.popleft()
            if stack and (stack[-1] == "(" and q == ')'):
                stack.pop()
            else:
                stack.append(q)
    if stack:
        return False
    else:
        return True


def solution(p):
    def recurrent(w):
        if w == '':
            return ''
        cnt_left = 0
        cnt_right = 0
        for i in range(len(w)):
            if w[i] == '(':
                cnt_left += 1
            elif w[i] == ')':
                cnt_right += 1
            if (cnt_left != 0 and cnt_right != 0) and cnt_left == cnt_right:
                u = w[:i + 1]
                v = w[i + 1:]
                break
        if is_right(u):
            u = u + recurrent(v)
            return u
        else:
            new = '(' + recurrent(v) + ')'
            u = u[1:-1]
            for c in u:
                if c == '(':
                    new += ')'
                else:
                    new += '('
            return new

    return recurrent(p)