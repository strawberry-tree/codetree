n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
commands = [int(input()) for _ in range(m)]

# Please write your code here.
# 0_index 사용
commands = [c - 1 for c in commands]

# 범위 안에 있나 확인
def in_check(x, y):
    return 0 <= x < n and 0 <= y < n

# cx, cy 중심에서 폭탄이 터질 때, 터지는 위치의 값을 False로 설정해 반환
def explode_check(cx, cy):
    dxs = [-1, 0, 1, 0]
    dys = [0, -1, 0, 1]

    temp = [[False] * n for _ in range(n)]

    max_radius = grid[cx][cy]

    temp[cx][cy] = True

    for radius in range(1, max_radius):
        for dx, dy in zip(dxs, dys):
            nx, ny = cx + radius * dx, cy + radius * dy

            if in_check(nx, ny):
                temp[nx][ny] = True
    
    return temp

# 터지는 위치를 고려해, 중력을 적용한 배열 반환
def gravity_drop(temp):
    result = [[0] * n for _ in range(n)]

    for j in range(n):
        new_i = n - 1
        for i in range(n - 1, -1, -1):
            if temp[i][j] is True:
                continue
            result[new_i][j] = grid[i][j]
            new_i -= 1
    
    return result

# 열 번호를 확인했을 때 어디 터뜨릴지 확인
def bomb_location(y):
    for i in range(n):
        if grid[i][y] != 0:
            return i
    return None

for y_loc in commands:
    x_loc = bomb_location(y_loc)
    if x_loc is None:
        continue
    temp = explode_check(x_loc, y_loc)
    grid = gravity_drop(temp)

for i in range(n):
    for j in range(n):
        print(grid[i][j], end=" ")
    print()