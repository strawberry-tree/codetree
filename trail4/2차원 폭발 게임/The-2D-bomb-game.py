n, m, k = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

# 터지는 폭탄이 있는 칸을 0으로 변경하여 반환한다.
def explode_check(grid):
    temp = [row[:] for row in grid]
    exploded = False # 하나라도 터진 경우 True

    for j in range(n):
        if grid[n-1][j] == 0:
            continue

        curr_value = grid[n - 1][j]
        streak = 1
        streak_start = n - 1

        for i in range(n - 2, -1, -1):
            if grid[i][j] == 0:
                break
            if grid[i][j] == curr_value:
                streak += 1
            else:
                # 일단 터뜨리고 (i + 1번째부터 i + 1 + m)
                if curr_value != 0 and streak >= m:
                    for k in range(streak):
                        temp[streak_start - k][j] = 0
                    exploded = True
                # 초기화
                curr_value = grid[i][j]
                streak = 1
                streak_start = i

        if curr_value != 0 and streak >= m:
            for k in range(streak):
                temp[streak_start - k][j] = 0
            exploded = True
    return temp, exploded

# 0인 칸을 무시하고 중력을 고려해 떨어뜨린다.
def gravity_drop(grid):
    result = [[0] * n for _ in range(n)]

    for j in range(n):
        curr_i = n - 1
        for i in range(n - 1, -1, -1):
            if grid[i][j] == 0:
                continue
            result[curr_i][j] = grid[i][j]
            curr_i -= 1
    
    return result

# 시계 방향으로 90도 회전한다
def rotate(grid):
    result = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            result[i][j] = grid[n - 1 - j][i]
    return result

# K번 반복
for _ in range(k):
    while True:
        temp, exploded = explode_check(grid)
        if not exploded:
            break
        grid = gravity_drop(temp)
    grid = gravity_drop(rotate(grid))

# 남은 터질 폭탄이 있으면 계속 반복
while True:
    temp, exploded = explode_check(grid)
    if not exploded:
        break
    grid = gravity_drop(temp)

# 최종 폭탄의 수
count = 0
for i in range(n):
    for j in range(n):
        if grid[i][j] != 0:
            count += 1

print(count)
    
