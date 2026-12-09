def solution(files):
    answer = []
    numbers = '0123456789'
    q = []      # [[정렬을 위한 소문자 HEAD, 앞 0이 제거된 NUMBER, 원래 index], ...]
    for i in range(len(files)):
        head = ''
        num = ''
        for j in range(len(files[i])):
            if files[i][j] in numbers:
                num = files[i][j:]
                break
            else:
                head += files[i][j]
        for j in range(len(num)):
            if num[j] not in numbers:
                num = num[:j]
                break
        q.append([head.lower(), int(num), i])
    q.sort(key = lambda x: (x[0], x[1], x[2]))
    for i in range(len(q)):
        answer.append(files[q[i][2]])
    return answer