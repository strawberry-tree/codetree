n, k = map(int, input().split())
str = " " + input()

# Please write your code here.

# 현재 i번째 보석까지 고려했고 j번 이동햇을 때 보석 먹을 수 있나 체크
def can_get_jewel(i, j):
    # 짝수번이동시 왼쪽, 홀수번이동시 오른쪽
    if j % 2 == 0:
        return str[i] == 'L'
    return str[i] == 'R'

MINF = -float('inf')
dp = [[MINF] * (k + 1) for _ in range(n + 1)]
dp[0][0] = 0
dp[0][1] = 0

for i in range(1, n + 1):
    for j in range(k + 1):
        if can_get_jewel(i, j):
            jewel_plus = 1
        else:
            jewel_plus = 0

        # 이동하지 않음
        dp[i][j] = max(dp[i][j], dp[i - 1][j] + jewel_plus)

        # 이동함
        if j >= 1:
            dp[i][j] = max(dp[i][j], dp[i - 1][j - 1] + jewel_plus)

answer = max(dp[n])
print(answer)