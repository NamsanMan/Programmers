def solution(n, times):
    times.sort()
    lo, hi = 1, times[-1] * n
    answer = hi
    while lo <= hi:
        mid = (lo + hi) // 2
        left = n
        for i in range(len(times)):
            if left <= 0:
                break
            left = left - (mid // times[i])
        if left <= 0:
            answer = mid
            hi = mid -1
        else:
            lo = mid + 1
    return answer