def solution(orders, course):
    answer = []
    new_orders = []
    for i in range(len(orders)):
        row = []
        for j in range(len(orders[i])):
            row.append(orders[i][j])
        row.sort()
        s = ''
        for j in range(len(row)):
            s += row[j]
        new_orders.append(s)

    # 조각 1: 주문 하나에서 길이 k짜리 묶음 전부 만들기
    def make_combos(order, k):
        result = []
        cur = []
        def dfs(start):
            if len(cur) == k:                  # k개를 골랐으면 묶음 완성
                result.append(''.join(cur))
                return
            for i in range(start, len(order)):
                cur.append(order[i])           # i번 메뉴 고르기
                dfs(i + 1)                     # 다음 메뉴는 i 뒤에서만
                cur.pop()                      # 내려놓고 다음 메뉴 시도
        dfs(0)
        return result

    for k in course:
        # 조각 2: 모든 주문에서 묶음 개수 세기
        count = {}
        for order in new_orders:
            for combo in make_combos(order, k):
                if combo in count:
                    count[combo] += 1
                else:
                    count[combo] = 1

        # 조각 3: 가장 많이 나온 묶음 고르기 (2명 이상)
        if count:
            best = max(count.values())
            if best >= 2:
                for combo in count:
                    if count[combo] == best:
                        answer.append(combo)

    answer.sort()
    return answer