A = input()
B = input()

# Please write your code here.
N = len(A)
M = len(B)

A = " " + A
B = " " + B
dp = [[0] * (M + 1) for _ in range(N + 1)]
path = [[(0, 0)] * (M + 1) for _ in range(N + 1)]

for i in range(1, N + 1):
    for j in range(1, M + 1):
        if A[i] == B[j]:
            dp[i][j] = dp[i-1][j-1] + 1
            path[i][j] = (i - 1, j - 1)
        elif dp[i-1][j] >= dp[i][j-1]:
            dp[i][j] = dp[i-1][j]
            path[i][j] = (i - 1, j)
        else:
            dp[i][j] = dp[i][j - 1]
            path[i][j] = (i, j - 1)

# 맨 끝점에서 시작
x = N
y = M
target = dp[N][M]   # 최장 공통 부분 수열의 길이
letters = []

while len(letters) < target:
    if A[x] == B[y]:
        letters.append(A[x])
    x, y = path[x][y]

letters.reverse()
answer = "".join(letters)
print(answer)
