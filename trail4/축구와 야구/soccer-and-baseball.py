n = int(input())
s = [0]
b = [0]
for _ in range(n):
    si, bi = map(int, input().split())
    s.append(si)
    b.append(bi)

# Please write your code here.
MINF = -float('inf')

dp = [[[MINF] * 10 for _ in range(12)] for _ in range(n + 1)]
dp[0][0][0] = 0

for i in range(1, n + 1):
    for j in range(12):
        for k in range(10):
            # 해당 선수를 고르지 않음
            dp[i][j][k] = max(dp[i][j][k], dp[i-1][j][k])

            # 축구 선수로 고름
            if j >= 1:
                dp[i][j][k] = max(dp[i][j][k], dp[i-1][j - 1][k] + s[i])

            # 야구 선수로 고름
            if k >= 1:
                dp[i][j][k] = max(dp[i][j][k], dp[i - 1][j][k - 1] + b[i])


answer = dp[n][11][9]
print(answer)