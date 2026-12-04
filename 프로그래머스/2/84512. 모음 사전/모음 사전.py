def solution(word):
    words = 'AEIOU'
    dictionary = []
    def dfs(s):
        if s:
            dictionary.append(s)
        for w in words:
            if len(s) < 5:
                s += w
                dfs(s)
                s = s[:-1]
            
    dfs('')
    return dictionary.index(word) + 1