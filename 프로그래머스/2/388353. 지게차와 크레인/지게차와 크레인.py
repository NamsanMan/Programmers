def solution(storage, requests):
    answer = 0
    H, W = len(storage), len(storage[0])
    stage = []
    for i in range(H):
        row = []
        for j in range(W):
            row.append(storage[i][j])
        stage.append(row)
    for req in requests:
        # 외부연결 빈공간은 0으로, 내부 빈공간은 -1로. 전부 일단 -1로 하고 마지막에 0인것만 따로 갱신.
        if len(req) == 2:
            for r in range(H):
                for c in range(W):
                    if stage[r][c] == req[0]:
                        stage[r][c] = -1
        elif len(req) == 1:
            for r in range(H):
                for c in range(W):
                    if stage[r][c] == req[0]:
                        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                            nr, nc = r + dr, c + dc
                            if (r == 0 or r == H - 1) or (c == 0 or c == W - 1) or (0 <= nr < H and 0 <= nc < W and stage[nr][nc] == 0):
                                stage[r][c] = -1
        changed = True
        while changed:
            changed = False
            for r in range(H):
                for c in range(W):
                    if stage[r][c] == -1:
                        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                            nr, nc = r + dr, c + dc
                            if (r == 0 or r == H - 1) or (c == 0 or c == W - 1) or (0 <= nr < H and 0 <= nc < W and stage[nr][nc] == 0):
                                stage[r][c] = 0
                                changed = True
    for r in range(H):
        for c in range(W):
            if stage[r][c] != 0 and stage[r][c] != -1:
                answer += 1

    return answer