def solution(schedules, timelogs, startday):
    answer = 0
    for i in range(len(timelogs)):
        flag = False
        for j in range(len(timelogs[0])):
            if not ((j + startday) % 7 == 6 or (j + startday) % 7 == 0):
                limit = schedules[i] + 10
                if limit % 100 >= 60:
                    limit += 40
                if timelogs[i][j] > limit:
                    flag = True
                    break
        if not flag:
            answer += 1
    return answer