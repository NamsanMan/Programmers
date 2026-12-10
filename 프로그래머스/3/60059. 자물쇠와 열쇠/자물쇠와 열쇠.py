# 회전의 경우의 수는 최대 3회
def rotate_clockwise_90(in_arr):
    out_arr = []
    for r in range(len(in_arr)):
        row = []
        for c in range(len(in_arr[0])):
            row.append(in_arr[len(in_arr) - 1 - c][r])
        out_arr.append(row)
    return out_arr

def solution(key, lock):
    M, N = len(key), len(lock)
    # key가 M x M
    # lock이 N x N 이며 M <= N임
    key1 = key[:]
    key2 = rotate_clockwise_90(key1)
    key3 = rotate_clockwise_90(key2)
    key4 = rotate_clockwise_90(key3)
    # 검사를 위한 canvas가 필요
    canvas = [[0] * (2 * M + N - 2) for _ in range((2 * M + N - 2))]
    for r in range(M - 1, (M - 1) + (N - 1) + 1):
        for c in range(M - 1, (M - 1) + (N - 1) + 1):
            canvas[r][c] = lock[r - (M - 1)][c - (M - 1)]
    # 저장용
    save = [row[:] for row in canvas]
    # key의 위치 이동
    for i in range(0, M + N - 1):
        for j in range(0, M + N - 1):
            # canvas 채우기
            for r in range(i, i + M):
                for c in range(j, j + M):
                    canvas[r][c] += key1[r - i][c - j]
            # 검사
            flag = False
            for r in range((M - 1), (M + N - 1)):
                for c in range((M - 1), (M + N - 1)):
                    if canvas[r][c] != 1:
                        canvas = [row[:] for row in save]
                        flag = True
                        break
                if flag:
                    break
            if not flag:
                return True
            # canvas 채우기
            for r in range(i, i + M):
                for c in range(j, j + M):
                    canvas[r][c] += key2[r - i][c - j]
            # 검사
            flag = False
            for r in range((M - 1), (M + N - 1)):
                for c in range((M - 1), (M + N - 1)):
                    if canvas[r][c] != 1:
                        canvas = [row[:] for row in save]
                        flag = True
                        break
                if flag:
                    break
            if not flag:
                return True
            # canvas 채우기
            for r in range(i, i + M):
                for c in range(j, j + M):
                    canvas[r][c] += key3[r - i][c - j]
            # 검사
            flag = False
            for r in range((M - 1), (M + N - 1)):
                for c in range((M - 1), (M + N - 1)):
                    if canvas[r][c] != 1:
                        canvas = [row[:] for row in save]
                        flag = True
                        break
                if flag:
                    break
            if not flag:
                return True
            # canvas 채우기
            for r in range(i, i + M):
                for c in range(j, j + M):
                    canvas[r][c] += key4[r - i][c - j]
            # 검사
            flag = False
            for r in range((M - 1), (M + N - 1)):
                for c in range((M - 1), (M + N - 1)):
                    if canvas[r][c] != 1:
                        canvas = [row[:] for row in save]
                        flag = True
                        break
                if flag:
                    break
            if not flag:
                return True




    return False