A = input()
B = input()

# Please write your code here.
N = len(A)
M = len(B)

A = " " + A
B = " " + B
dp = [[0] * (M + 1) for _ in range(N + 1)]

for i in range(1, N + 1):
    for j in range(1, M + 1):
        if A[i] == B[j]:
            dp[i][j] = dp[i-1][j-1] + 1
        else:
            dp[i][j] = max(dp[i-1][j], dp[i][j-1])

# 맨 끝점에서 시작
x = N
y = M
letters = []

while dp[x][y] > 0:
    if A[x] == B[y]:
        letters.append(A[x])
        x -= 1
        y -= 1
    else:
        # x == 0 or y == 0인 경우 dp[x][y] = 0이니까 문제될 게 없음.
        if dp[x - 1][y] >= dp[x][y - 1]:
            x -= 1
        else:
            y -= 1

letters.reverse()
answer = "".join(letters)
print(answer)