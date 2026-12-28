N, M = map(int, input().split())
w, v = zip(*[tuple(map(int, input().split())) for _ in range(N)])
w, v = list(w), list(v)

# Please write your code here.
MINF = -float('inf')

dp = [0] * (M + 1)

for i in range(N):
    weight, value = w[i], v[i]
    for j in range(M, -1, -1):
        if j >= weight:
            dp[j] = max(dp[j], dp[j - weight] + value)

print(dp[-1])
