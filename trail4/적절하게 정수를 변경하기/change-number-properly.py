N, M = map(int, input().split())
a = [0] + list(map(int, input().split()))

# Please write your code here.
# dp[i][j][k]: i번째 원소까지 고려했을 때, 마지막 원소가 j / 지금까지 원소 인접 횟수가 k일 때 유사도의 최댓값
MINF = -float('inf')
dp = [[[MINF] * (M + 1) for _ in range(5)] for _ in range(N + 1)]

for j in range(1, 5):
    if a[1] == j: 
        dp[1][j][0] = 1
    else:
        dp[1][j][0] = 0

for i in range(2, N + 1):
    
    for j in range(1, 5):
        plus_value = 1 if a[i] == j else 0

        # k == 0일 때는, 직전과 같은 숫자를 하나 붙이는 경우만 고려
        dp[i][j][0] = dp[i - 1][j][0] + plus_value

        # k >= 1일 때는, 직전과 같은 숫자를 붙이는 경우 / 직전과 숫자를 바꾸는 경우 2가지 고려
        for k in range(1, M + 1):
            # 같은 숫자를 붙이는 경우
            dp[i][j][k] = dp[i - 1][j][k] + plus_value

            # 숫자를 j로 바꾸는 경우
            for w in range(1, 5):
                if j == w:
                    continue
                dp[i][j][k] = max(dp[i][j][k], dp[i - 1][w][k - 1] + plus_value)
            
answer = max(max(row) for row in dp[N])
print(answer)