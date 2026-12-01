def solution(m, n, board):
    answer = 0
    H, W = m, n
    new_board = []
    for r in range(H):
        row = []
        for c in range(W):
            row.append(board[r][c])
        new_board.append(row)
    
    continue_flag = True
    while continue_flag:
        marked = [[False] * W for _ in range(H)]
        continue_flag = False       # 한번이라도 matching이 되면 이걸 True로 바꿔줘야됨
        # 검사
        for r in range(H - 1):
            for c in range(W - 1):
                if new_board[r][c] != -1:       # 빈 공간을 -1로 표기
                    current = new_board[r][c]
                    mark_flag = True
                    for i in range(r, r + 2):
                        for j in range(c, c + 2):
                            if new_board[i][j] != current:
                                mark_flag = False
                                break
                        if not mark_flag:
                            break
                    if mark_flag:
                        continue_flag = True
                        for i in range(r, r + 2):
                            for j in range(c, c + 2):
                                marked[i][j] = True
        if continue_flag:
            # 제거 후 new_board 갱신
            for c in range(W):
                column = []
                for r in range(H - 1, -1, -1):
                    if marked[r][c] == False and new_board[r][c] != -1:
                        column.append(new_board[r][c])
                while len(column) < H:
                    column.append(-1)
                for r in range(H - 1, -1, -1):
                    new_board[r][c] = column[H - r - 1]
                    

    for r in range(H):
        for c in range(W):
            if new_board[r][c] == -1:
                answer += 1
    
    return answer