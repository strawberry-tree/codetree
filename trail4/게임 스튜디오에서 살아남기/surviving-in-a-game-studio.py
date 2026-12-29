n = int(input())

# Please write your code here.
dp = [[[0] * 3 for _ in range(3)] for _ in range(n + 1)]
dp[0][0][0] = 1
mod = 10**9 + 7

for i in range(n):
    for j in range(3):
        for k in range(3):
            dp[i + 1][j][0] += dp[i][j][k]
            dp[i + 1][j][0] %= mod

            if k <= 1:
                dp[i + 1][j][k + 1] += dp[i][j][k]
                dp[i + 1][j][k + 1] %= mod
            
            if j <= 1:
                dp[i + 1][j + 1][0] += dp[i][j][k]
                dp[i + 1][j + 1][0] %= mod

answer = sum(sum(row) for row in dp[n])
answer %= mod

print(answer)