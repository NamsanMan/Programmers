import sys
input = sys.stdin.readline

# N개의 시험장. 총감독관은 B명 감독가능(한 시험장). 부감독관은 C명 감독가능(한 시험장).
N = int(input())
A = list(map(int, input().split()))
B, C = map(int, input().split())

answer = len(A)
for i in range(len(A)):
    if A[i] - B < 0:
        A[i] = 0
    else:
        A[i] -= B

for i in range(len(A)):
    if A[i] != 0:
        if A[i] % C == 0:
            n = (A[i] // C)
        else:
            n = (A[i] // C) + 1
        answer += n

print(answer)