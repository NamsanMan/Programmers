def solution(friends, gifts):
    answer = [0] * len(friends)
    gift_matrix = [[0] * len(friends) for _ in range(len(friends))]
    for i in range(len(gifts)):
        give_idx = 0
        recieve_idx = 0
        for j in range(len(friends)):
            if friends[j] == gifts[i].split()[0]:
                give_idx = j
            if friends[j] == gifts[i].split()[1]:
                recieve_idx = j
        gift_matrix[give_idx][recieve_idx] += 1
    factor = [0] * len(friends)
    for r in range(len(gift_matrix)):
        for c in range(len(gift_matrix[r])):
            factor[r] += gift_matrix[r][c]
    for c in range(len(gift_matrix[0])):
        for r in range(len(gift_matrix)):
            factor[c] -= gift_matrix[r][c]

    # answer에는 받는것만 계산
    for r in range(len(gift_matrix)):
        for c in range(len(gift_matrix[0])):
            if r != c:
                if gift_matrix[r][c] != 0 or gift_matrix[c][r] != 0:
                    if gift_matrix[r][c] > gift_matrix[c][r]:
                        answer[r] += 1
                    elif gift_matrix[r][c] == gift_matrix[c][r]:
                        if factor[r] > factor[c]:
                            answer[r] += 1
                elif gift_matrix[r][c] == 0 and gift_matrix[c][r] == 0:
                    if factor[r] > factor[c]:
                        answer[r] += 1
    
    return max(answer)