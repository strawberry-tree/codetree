n = int(input())

# Please write your code here.
dp = [0] * (n + 1)
MOD = 1_000_000_007

for i in range(n + 1):
    if i == 0:
        dp[0] = 1
    elif i == 1:
        dp[1] = 2
    elif i == 2:
        dp[2] = 7
    else:
        dp[i] = (dp[i - 1] * 2 + dp[i - 2] * 3) % MOD
        for j in range(i - 2):
            dp[i] = (dp[i] + 2 * dp[j]) % MOD

answer = dp[n]
print(answer)
