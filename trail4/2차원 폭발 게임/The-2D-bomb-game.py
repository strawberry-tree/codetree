from pickle import TRUE

n, m, k = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

# 연속 숫자의 끝점을 판단한다. (끝점: 연속되는 숫자 마지막 idx + 1)
def get_end_of_streak(start_i, j, grid):
    value = grid[start_i][j]

    # 도중에 틀린 숫자가 있는 경우, 해당 점은 끝점
    for i in range(start_i + 1, n):
        if grid[i][j] != value:
            return i
    
    # 끝까지 간 경우, 끝점은 n
    return n

# 터지는 폭탄이 있는 칸을 0으로 변경하여 반환한다.

def explode_check(grid):
    temp = [row[:] for row in grid]
    exploded = False # 하나라도 터진 경우 True

    for j in range(n):
        start_idx = 0
        while start_idx < n:
            end_idx = get_end_of_streak(start_idx, j, grid)
            if grid[start_idx][j] != 0 and end_idx - start_idx >= m:
                for exp_idx in range(start_idx, end_idx):
                    temp[exp_idx][j] = 0
                exploded = True
            start_idx = end_idx

        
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
    
