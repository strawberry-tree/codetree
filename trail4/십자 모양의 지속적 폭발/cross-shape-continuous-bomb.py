n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
commands = [int(input()) for _ in range(m)]

# Please write your code here.
# 0_index 사용
commands = [c - 1 for c in commands]

# 범위 안에 있나 확인
def in_check(x, y):
    return 0 <= x < n and 0 <= y < n

# cx, cy에서 폭탄이 터질때, x, y도 터지는지 확인
def explode_check(x, y, cx, cy, radius):

    check1 = x == cx and abs(y - cy) < radius
    check2 = y == cy and abs(x - cx) < radius
    return check1 or check2
    

# cx, cy 중심에서 폭탄이 터질 때, 터지는 위치의 값을 False로 설정해 반환
def explode(cx, cy):
    radius = grid[cx][cy]
    for i in range(n):
        for j in range(n):
            if explode_check(i, j, cx, cy, radius):
                grid[i][j] = 0


# 터지는 위치를 고려해, 중력을 적용한 배열 반환
def gravity_drop():
    result = [[0] * n for _ in range(n)]

    for j in range(n):
        new_i = n - 1
        for i in range(n - 1, -1, -1):
            if grid[i][j] == 0:
                continue
            result[new_i][j] = grid[i][j]
            new_i -= 1

    for i in range(n):
        for j in range(n):
            grid[i][j] = result[i][j]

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
    explode(x_loc, y_loc)
    gravity_drop()


for i in range(n):
    for j in range(n):
        print(grid[i][j], end=" ")
    print()