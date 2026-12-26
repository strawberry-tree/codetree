n = int(input())
num = list(map(int, input().split()))

# Please write your code here.

INF = float('inf')
dp = [INF] * n
dp[0] = 0

for i in range(1, n):
    for j in range(i):
        if i <= j + num[j]:
            dp[i] = min(dp[i], dp[j] + 1)

result = dp[-1]

if result >= INF:
    print(-1)
else:
    print(result)