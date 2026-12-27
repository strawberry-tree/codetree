n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.
MINF = -float('inf')
dp = [[MINF] * m for _ in range(n)]
dp[0][0] = 1

for i in range(n):
    for j in range(m):

        # (1) 한칸이상 왼쪽, 한칸이상 위쪽에서 이동
        for pi in range(i):
            for pj in range(j):
                
                # (2) 현재 수가 더 커야 함
                if grid[pi][pj] < grid[i][j]:
                    dp[i][j] = max(dp[i][j], dp[pi][pj] + 1)

answer = max(max(row) for row in dp)
print(answer)