def solution(park, routes):
    H, W = len(park), len(park[0])
    for i in range(len(park)):
        for j in range(len(park[0])):
            if park[i][j] == 'S':
                start = [i, j]
    location = start

    for route in routes:
        op = route.split()[0]
        n = int(route.split()[1])
        if op == 'N':
            nr, nc = location[0] - n, location[1]
            flag = False
            if 0 <= nr < H:
                for r in range(location[0], nr - 1, -1):
                    if park[r][nc] == 'X':
                        flag = True
                        break

                if not flag:
                    location = [nr, nc]
                else:
                    continue
        elif op == 'S':
            nr, nc = location[0] + n, location[1]
            flag = False
            if 0 <= nr < H:
                for r in range(location[0], nr + 1):
                    if park[r][nc] == 'X':
                        flag = True
                        break

                if not flag:
                    location = [nr, nc]
                else:
                    continue
        elif op == 'W':
            nr, nc = location[0], location[1] - n
            flag = False
            if 0 <= nc < W:
                for c in range(location[1], nc - 1, -1):
                    if park[nr][c] == 'X':
                        flag = True
                        break

                if not flag:
                    location = [nr, nc]
                else:
                    continue
        elif op == 'E':
            nr, nc = location[0], location[1] + n
            flag = False
            if 0 <= nc < W:
                for c in range(location[1], nc + 1):
                    if park[nr][c] == 'X':
                        flag = True
                        break

                if not flag:
                    location = [nr, nc]
                else:
                    continue

        
    return location