def solution(arr):
    answer = [0, 0]
    def compress(r, c, n):
        compare = arr[r][c]
        compress_flag = False
        for i in range(r, r + n):
            for j in range(c, c + n):
                if compare != arr[i][j]:
                    compress_flag = True
                    break
            if compress_flag == True:
                break
        if compress_flag == False:
            answer[compare] += 1
        else:
            compress(r, c, n // 2)
            compress(r + n // 2, c, n // 2)
            compress(r, c + n // 2, n // 2)
            compress(r + n // 2, c + n // 2, n // 2)
        
    compress(0, 0, len(arr))    
    return answer