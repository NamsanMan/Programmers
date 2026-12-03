def solution(k, dungeons):
    answer = set()
    visited = [False] * len(dungeons)
    def dfs(current_health):
        continue_flag = False
        for i in range(len(dungeons)):
            if not visited[i] and current_health >= dungeons[i][0]:
                continue_flag = True
                break
        if not continue_flag:
            cnt = 0
            for i in range(len(dungeons)):
                if visited[i] == True:
                    cnt += 1
            answer.add(cnt)
            return
        for i in range(len(dungeons)):
            if visited[i] == True:
                continue
            if current_health >= dungeons[i][0]:
                visited[i] = True
                dfs(current_health - dungeons[i][1])
                visited[i] = False
    dfs(k)
    if not len(answer):
        return 0
    else:
        return max(answer)