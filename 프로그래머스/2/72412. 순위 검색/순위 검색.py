def lower_bound(arr, x):
    lo, hi = 0, len(arr) - 1
    idx = len(arr)               # x 이상인 값이 없으면 끝 위치 → 개수 0
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] >= x:
            idx = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return idx


def solution(info, query):
    answer = []
    dic_info = []
    for i in range(len(info)):
        row = info[i].split()
        row[4] = int(row[4])
        dic_info.append(row)

    groups = {}
    for lang, job, career, food, score in dic_info:
        for a in (lang, '-'):
            for b in (job, '-'):
                for c in (career, '-'):
                    for d in (food, '-'):
                        key = (a, b, c, d)
                        if key not in groups:
                            groups[key] = []
                        groups[key].append(score)

    for key in groups:
        groups[key].sort()

    dic_query = []
    for i in range(len(query)):
        row = query[i].split(" and ")
        food = row[3].split()[0]
        score = int(row[3].split()[1])
        row.pop()
        row.append(food)
        row.append(score)
        dic_query.append(row)

    for lang, job, career, food, score in dic_query:
        scores = groups.get((lang, job, career, food), [])
        answer.append(len(scores) - lower_bound(scores, score))
    return answer