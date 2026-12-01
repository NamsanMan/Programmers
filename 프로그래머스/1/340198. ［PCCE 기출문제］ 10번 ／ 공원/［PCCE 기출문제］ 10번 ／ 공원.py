def solution(mats, park):
    answer = 0
    H, W = len(park), len(park[0])
    for i in range(H):
        for j in range(W):
            if park[i][j] == '-1':
                skip_flag = False
                for mat in mats:
                    if i + mat - 1 < H and j + mat - 1 < W:
                        for r in range(i, i + mat):
                            for c in range(j, j + mat):
                                if park[r][c] != '-1':
                                    skip_flag = True
                                    break
                            if skip_flag:
                                break
                    else:
                        continue
                    if skip_flag:
                        continue
                    answer = max(answer, mat)
                    
    if answer == 0:
        return -1
    else:
        return answer