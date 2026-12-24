# Please write your code here.

def in_check(x, y):
    return 1 <= x <= N and 1 <= y <= N

def change_dir(dir):
    change_dict = {"L": "R", "R": "L", "U": "D", "D": "U"}
    return change_dict[dir]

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

    temp = [[list() for _ in range(N + 1)] for _ in range(N + 1)]

    # 이동
    for cx in range(1, N + 1):
        for cy in range(1, N + 1):
            dir = grid[cx][cy]
            if dir is None:
                continue
            
            nx, ny = cx + dxs[dir], cy + dys[dir]

            # 이동이 가능하다
            if in_check(nx, ny):
                temp[nx][ny].append(dir)
            # 벽을 친다
            else:
                temp[cx][cy].append(change_dir(dir))
    return temp

# 충돌된 칸은 모두 제거
def remove_duplicated(temp):
    result = [[None] * (N + 1) for _ in range(N + 1)]

    for i in range(1, N + 1):
        for j in range(1, N + 1):
            if len(temp[i][j]) == 1:
                marble = temp[i][j][0]
                result[i][j] = marble

    return result

# 시행을 종료할지 판단
def end_check(curr, visited):
    nums = []
    visited_list = []
    marbles_count = 0

    for i in range(1, N + 1):
        for j in range(1, N + 1):
            dir = curr[i][j]
            if dir is None:
                visited_list.append("X")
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
        temp = move_marbles(curr)
        curr = remove_duplicated(temp)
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