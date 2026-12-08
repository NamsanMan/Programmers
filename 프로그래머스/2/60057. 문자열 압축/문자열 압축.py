def solution(s):
    answer = []
    crop_size = 1
    answer.append(len(s))
    # 압축만 검사
    while crop_size <= len(s) // 2:
        cropped_s = []
        for i in range(0, len(s), crop_size):
            cropped_s.append(s[i:i + crop_size])
        new_s = ''
        idx = 0
        while idx < len(cropped_s):
            num = 1
            for i in range(idx, len(cropped_s)):
                if i != idx and cropped_s[idx] == cropped_s[i]:
                    num += 1
                elif cropped_s[idx] != cropped_s[i]:
                    break
            if num == 1:
                new_s += cropped_s[idx]
                idx += 1
            else:
                new_s = new_s + str(num) + cropped_s[idx]
                idx += num

        crop_size += 1
        answer.append(len(new_s))
    return min(answer)