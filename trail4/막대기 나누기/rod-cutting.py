n = int(input())
profit = [0] + list(map(int, input().split()))

# Please write your code here.
dp = profit[:]

for i in range(2, n + 1):
    half_point = i // 2
    for j in range(1, half_point + 1):
        dp[i] = max(dp[i], dp[j] + dp[i - j])

print(max(dp))
