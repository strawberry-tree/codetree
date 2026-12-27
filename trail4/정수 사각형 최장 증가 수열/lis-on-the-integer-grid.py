import sys

sys.setrecursionlimit(10**9)

n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

MINF = -float('inf')

memo = [[MINF] * n for _ in range(n)]
dxs = [-1, 0, 1, 0]
dys = [0, -1, 0, 1]

# 칸 x1, y1에서 x2, y2인 칸으로 갈 수 있나 체크
def can_go(x1, y1, x2, y2):

    if not (0 <= x2 < n and 0 <= y2 < n):
        return False
    
    before_value = grid[x1][y1]
    after_value = grid[x2][y2]
    return after_value > before_value

def get_memo_value(x, y):
    # 이미 값이 있으면 재계산하지 않는다.
    if memo[x][y] > MINF:
        return memo[x][y]

    result = 1
    for dx, dy in zip(dxs, dys):
        nx, ny = x + dx, y + dy

        if not can_go(x, y, nx, ny):
            continue
        
        result = max(result, 1 + get_memo_value(nx, ny))
    
    memo[x][y] = result
    return result

for i in range(n):
    for j in range(n):
        get_memo_value(i, j)


answer = max(max(row) for row in memo)
print(answer)

        
    