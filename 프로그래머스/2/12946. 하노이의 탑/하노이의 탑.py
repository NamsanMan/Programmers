def solution(n):
    answer = []
    
    def hanoi(plate, start, temp, end):
        if plate == 1:
            answer.append([start, end])
            return
        hanoi(plate - 1, start, end, temp)
        answer.append([start, end])
        hanoi(plate - 1, temp, start, end)
    
    hanoi(n, 1, 2, 3)
    return answer