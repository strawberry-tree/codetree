N, M = map(int, input().split())
nums = [0] + list(map(int, input().split()))

# Please write your code here.
def num_to_idx(num):
    return num + 20

dp = [[0] * 41 for _ in range(N + 1)]
dp[0][20] = 1

for i in range(1, N + 1):
    for j in range(41):
        k = nums[i]
        if not (j >= k):
            dp[i][j] = dp[i - 1][j + k]
        elif not (j + k <= 40):
            dp[i][j] = dp[i - 1][j - k]
        else:
            dp[i][j] = dp[i - 1][j - k] + dp[i - 1][j + k]

answer = dp[N][M + 20]
print(answer)