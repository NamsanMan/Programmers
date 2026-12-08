def solution(relation):
    answer = 0
    keys = []                                            # 추가: 찾은 후보키 목록
    def dfs(columns, key_length, start):                 # 변경: start 인자 추가
        nonlocal answer
        # 후보키를 다 고르면 검사 시작
        if len(columns) == key_length:
            # 추가: 최소성 검사
            for key in keys:
                if all(k in columns for k in key):       # 이미 찾은 후보키를 포함하면 탈락
                    return
            check_list = []
            for i in range(len(relation)):
                row = []
                for j in range(len(relation[i])):
                    if j in columns:
                        row.append(relation[i][j])
                check_list.append(row)
            # 변경: 중복 검사
            if len(set(tuple(row) for row in check_list)) == len(check_list):
                keys.append(columns[:])                  # 추가: 후보키로 저장 (복사)
                answer += 1
            return                                       # 변경: 유일하든 아니든 여기서 끝

        # 후보키를 고르기
        for i in range(start, len(relation[0])):         # 변경: start부터 (뒤에서만 고르기)
            columns.append(i)
            dfs(columns, key_length, i + 1)              # 변경: 다음은 i + 1부터
            columns.pop()

    for l in range(1, len(relation[0]) + 1):
        dfs([], l, 0)                                    # 변경: start = 0
    return answer