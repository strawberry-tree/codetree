n = int(input())
grid = [[0] * (n + 2)]
for _ in range(n):
    grid.append([0] + list(map(int, input().split())) + [0])

# Please write your code here.
def change_direction(curr_dir, bar_type):
    if bar_type == 1:
        bar_type_1_dict = {0: 3, 1: 2, 2: 1, 3: 0}
        return bar_type_1_dict[curr_dir]
    elif bar_type == 2:
        bar_type_2_dict = {0: 1, 1: 0, 2: 3, 3: 2}
        return bar_type_2_dict[curr_dir]

def in_check(x, y):
    return 1 <= x <= n and 1 <= y <= n

# cx, cy에서 현재 dir 방향으로 이동 중
# 결과: (새 x좌표, 새 y좌표, 새 이동 방향)
def move(cx, cy, dir):
    dxs = [0, 1, 0, -1]
    dys = [1, 0, -1, 0]
    
    dx, dy = dxs[dir], dys[dir]
    nx, ny = cx + dx, cy + dy

    # 방향이 바뀌는 경우
    if in_check(nx, ny) and grid[nx][ny] in [1, 2]:
        dir = change_direction(dir, grid[nx][ny])
    
    return nx, ny, dir

def get_start_position():
    start_positions = []

    for i in range(1, n + 1):
        # 0행에서 아래로 (1) 
        start_positions.append((0, i, 1))

        # 0열에서 오른쪽으로 (0)
        start_positions.append((i, 0, 0))

        # n+1(끝)행에서 위로 (3)
        start_positions.append((n + 1, i, 3))

        # n+1(끝)열에서 왼쪽으로 (2)
        start_positions.append((i, n + 1, 2))

    return start_positions

def simulate(cx, cy, cdir):
    time = 0

    while True:
        cx, cy, cdir = move(cx, cy, cdir)
        time += 1

        if not in_check(cx, cy):
            return time

def main():
    start_positions = get_start_position()
    answer = 0

    for x, y, dir in start_positions:
        answer = max(answer, simulate(x, y, dir))

    print(answer)

main()



