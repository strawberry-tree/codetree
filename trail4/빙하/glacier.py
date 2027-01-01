from collections import deque

n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

total_glaciers = sum(sum(row) for row in grid)

# Please write your code here.
dxs = [-1, 0, 1, 0]
dys = [0, -1, 0, 1]

def in_check(x, y):
    return 0 <= x < n and 0 <= y < m

# 바깥쪽 물은 True, 나머지는 False인 배열을 반환한다.
# 무조건 바깥물일 (0, 0) 에서 BFS 수행함으로써 찾을 수 있다
def get_outer_water(grid):
    outer_water = [[False] * m for _ in range(n)]
    outer_water[0][0] = True
    queue = deque([(0, 0)])

    while queue:
        cx, cy = queue.popleft()
        for dx, dy in zip(dxs, dys):
            nx, ny = cx + dx, cy + dy
            
            if in_check(nx, ny) and (not outer_water[nx][ny]) and grid[nx][ny] == 0:
                outer_water[nx][ny] = True
                queue.append((nx, ny))
    
    return outer_water

# 바깥물(outer_water True) 상하좌우에 있는 빙하(1)을 녹인다
def melt_glacier(grid, outer_water):
    glacier_count = 0
    for cx in range(n):
        for cy in range(m):
            if not outer_water[cx][cy]:
                continue
            for dx, dy in zip(dxs, dys):
                nx, ny = cx + dx, cy + dy
                if in_check(nx, ny) and grid[nx][ny] == 1:
                    glacier_count += 1
                    grid[nx][ny] = 0
    return glacier_count

time = 0
while total_glaciers > 0:
    time += 1
    outer_water = get_outer_water(grid)
    melted_glaciers = melt_glacier(grid, outer_water)
    total_glaciers -= melted_glaciers

print(time, melted_glaciers)