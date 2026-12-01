def solution(numbers, hand):
    answer = ''
    phone = ['123', '456', '789', '*0#']
    positions = []
    hand_position = [[3, 0], [3, 2]]    # left hand 위치, right hand 위치
    for n in numbers:
        row = []
        for i in range(len(phone)):
            for j in range(len(phone[0])):
                if str(n) == phone[i][j]:
                    row.append(i)
                    row.append(j)
        positions.append(row)
    for pos in positions:
        if pos[1] == 0:
            answer += 'L'
            hand_position[0] = [pos[0], pos[1]]
        elif pos[1] == 2:
            answer += 'R'
            hand_position[1] = [pos[0], pos[1]]
        else:
            left_dist = abs(hand_position[0][0] - pos[0]) + abs(hand_position[0][1] - pos[1])
            right_dist = abs(hand_position[1][0] - pos[0]) + abs(hand_position[1][1] - pos[1])
            if left_dist < right_dist:
                answer += 'L'
                hand_position[0] = [pos[0], pos[1]]
            elif left_dist > right_dist:
                answer += 'R'
                hand_position[1] = [pos[0], pos[1]]
            else:
                if hand == 'left':
                    answer += 'L'
                    hand_position[0] = [pos[0], pos[1]]
                else:
                    answer += 'R'
                    hand_position[1] = [pos[0], pos[1]]
    
    return answer