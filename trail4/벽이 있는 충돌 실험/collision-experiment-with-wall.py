# Please write your code here.

from queue import LifoQueue

def in_check(x, y):
    return 1 <= x <= N and 1 <= y <= N

def change_dir(dir):
    change_dict = {"L": "R", "R": "L", "U": "D", "D": "U"}
    return change_dict[dir]

# 이미 구슬이 겹치는지 확인
def marble_crash_check(temp, x, y, dir):
    if temp[x][y] == "X":
        return 
    if temp[x][y] is not None:
        temp[x][y] = "X"
        return
    temp[x][y] = dir

# 처음에 사용할 배열 만들기
def init_grid(x, y, d):
    grid = [[None] * (N + 1) for _ in range(N + 1)]

    for xi, yi, di in zip(x, y, d):
        grid[xi][yi] = di

    return grid

# 모든 구슬 이동
def move_marbles(grid):
    dxs = {"L": 0, "R": 0, "U": -1, "D": 1}
    dys = {"L": -1, "R": 1, "U": 0, "D": 0}

    temp = [[None] * (N + 1) for _ in range(N + 1)]

    # 이동
    for cx in range(1, N + 1):
        for cy in range(1, N + 1):
            dir = grid[cx][cy]
            if dir is None:
                continue
            
            nx, ny = cx + dxs[dir], cy + dys[dir]

            # 이동이 가능하다
            if in_check(nx, ny):
                marble_crash_check(temp, nx, ny, dir)
            # 벽을 친다
            else:
                marble_crash_check(temp, cx, cy, change_dir(dir))
    
    # 충돌된 칸 None으로 복귀
    for i in range(1, N + 1):
        for j in range(1, N + 1):
            if temp[i][j] == "X":
                temp[i][j] = None 
    return temp

# 시행을 종료할지 판단
def end_check(curr, visited):
    nums = []
    visited_list = []
    marbles_count = 0

    for i in range(1, N + 1):
        for j in range(1, N + 1):
            dir = curr[i][j]
            if dir is None:
                visited_list.append("_")
            else:
                visited_list.append(dir)
                marbles_count += 1

    # 남은 구슬이 없으면 종료
    if marbles_count == 0:
        return 0

    # 이전과 동일한 구슬 배열인 경우 종료

    visited_string = "".join(visited_list)
    if visited_string in visited:
        return marbles_count
    visited.add(visited_string)

    return -1

def simulate(x, y, d):
    visited = set()

    curr = init_grid(x, y, d)

    while True:
        curr = move_marbles(curr)
        result = end_check(curr, visited)

        if result != -1:
            return result

T = int(input())
for ti in range(T):
    N, M = map(int, input().split())
    x, y, d = [], [], []
    for _ in range(M):
        xi, yi, di = input().split()
        x.append(int(xi))
        y.append(int(yi))
        d.append(di)
    print(simulate(x, y, d))