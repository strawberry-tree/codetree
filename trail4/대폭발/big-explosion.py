n, m, r, c = map(int, input().split())

# Please write your code here.
grid = [[False] * n for _ in range(n)]
grid[r - 1][c - 1] = True

# 범위 안에 있는지 체크
def in_check(x, y):
    return 0 <= x < n and 0 <= y < n

# 상하좌우 폭탄 설치
def place_bomb(cx, cy, temp, t):
    dxs = [-1, 0, 1, 0]
    dys = [0, -1, 0, 1]
    radius = 2 ** (t - 1)

    for dx, dy in zip(dxs, dys):
        nx, ny = cx + dx * radius, cy + dy * radius

        if not in_check(nx, ny):
            continue

        temp[nx][ny] = True

# t초 폭탄 설치
def place_bombs(grid, t):
    temp = [row[:] for row in grid]
    
    for i in range(n):
        for j in range(n):
            if not grid[i][j]:
                continue
            place_bomb(i, j, temp, t)
            
    return temp

for i in range(1, m + 1):
    grid = place_bombs(grid, i)

answer = sum(sum(row) for row in grid)
print(answer)