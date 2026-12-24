n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
move_nums = list(map(int, input().split()))

# Please write your code here.
def init():
    # 격자, 각 원소는 정수들의 리스트
    position_list = [[None] * 3 for _ in range(n ** 2 + 1)]

    # (정수) : (i행, j열, 리스트 몇번째)
    stack_grid = [[list() for _ in range(n)] for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            value = grid[i][j]
            stack_grid[i][j].append(value)
            position_list[value][0] = i
            position_list[value][1] = j
            position_list[value][2] = 0
    return position_list, stack_grid 

def in_check(x, y):
    return 0 <= x < n and 0 <= y < n

# value의 여덟방향으로 인접한 정수 중 가장 큰 값이 있는 x, y 좌표 및 그 인덱스(z) 반환
def explore(value, position_list, stack_grid):
    sx, sy, sz = position_list[value]

    dxs = [-1, 0, 1, 0, -1, -1, 1, 1]
    dys = [0, -1, 0, 1, -1, 1, -1, 1]

    max_value = 0
    max_x, max_y = None, None

    for dx, dy in zip(dxs, dys):
        nx, ny = sx + dx, sy + dy

        if not in_check(nx, ny):
            continue

        for value in stack_grid[nx][ny]:
            if value > max_value:
                max_value = value
                max_x, max_y = nx, ny
    
    return max_x, max_y

# 원래 수를 새로운 위치로 옮긴다
def move(value, dest_x, dest_y, position_list, stack_grid):
    sx, sy, sz = position_list[value]
    dest_z = len(stack_grid[dest_x][dest_y])

    # 옮길 수들의 배열 (copy된 거 맞음)
    move_nums = stack_grid[sx][sy][sz:]

    # 새로운 위치로
    stack_grid[dest_x][dest_y].extend(move_nums)

    # 원래 위치에선 없앰
    stack_grid[sx][sy] = stack_grid[sx][sy][:sz]

    for i, move_num in enumerate(move_nums):
        position_list[move_num][0] = dest_x
        position_list[move_num][1] = dest_y
        position_list[move_num][2] = dest_z + i

def main():
    position_list, stack_grid = init()

    for move_num in move_nums:
        max_x, max_y = explore(move_num, position_list, stack_grid)

        if max_x is None and max_y is None:
            continue

        move(move_num, max_x, max_y, position_list, stack_grid)

    # 결과 출력
    for i in range(n):
        for j in range(n):
            if len(stack_grid[i][j]) == 0:
                print("None")
            else:
                print(*stack_grid[i][j][::-1], sep=" ")

    

main()