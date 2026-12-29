n = int(input())
l, m, r = [], [], []

for _ in range(n):
    left, mid, right = map(int, input().split())
    l.append(left)
    m.append(mid)
    r.append(right)

# Please write your code here.
MINF = -float('inf')
dp = [[[MINF] * 3 for _ in range(n)] for _ in range(3)]

# 첫줄
dp[0][0][0] = l[0]
dp[1][0][1] = m[0]
dp[2][0][2] = r[0]

# 둘째줄부터
for i in range(3):
    for j in range(1, n):
        for k in range(3):
            if k == 0:
                dp[i][j][k] = max(dp[i][j - 1][1], dp[i][j - 1][2]) + l[j]
            elif k == 1:
                dp[i][j][k] = max(dp[i][j - 1][0], dp[i][j - 1][2]) + m[j]
            elif k == 2:
                dp[i][j][k] = max(dp[i][j - 1][0], dp[i][j - 1][1]) + r[j]

left_max = max(dp[0][n-1][1], dp[0][n-1][2])
mid_max = max(dp[1][n-1][0], dp[1][n-1][2])
right_max = max(dp[2][n-1][0], dp[2][n-1][1])

print(max(left_max, mid_max, right_max))