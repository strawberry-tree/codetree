N = int(input())
x, y = map(int, input().split())

grid = [["."] * (N + 1) for _ in range(N + 1)]
for i in range(1, N + 1):
    row = input()
    for j in range(1, N + 1):
        grid[i][j] = row[j - 1]

# Please write your code here.
dis = [0, -1, 0, 1]
djs = [1, 0, -1, 0]

# 반시계 회전
def rotate(dir):
    return (dir + 1) % 4

# 시계 회전
def clock_rotate(dir):
    return (dir - 1) % 4

# 격자 내 있는지
def in_check(i, j):
    return 1 <= i <= N and 1 <= j <= N

# 해당 목적지로 이동 가능?
def can_go(i, j):
    if in_check(i, j) and grid[i][j] == "#":
        return False # 이동 불가
    return True # 이동 가능

# Step 1: 바라보는 방향으로 이동 가능?
def rotate_until_can_go(ci, cj, dir):
    for _ in range(4):
        di, dj = dis[dir], djs[dir]
        ni, nj = ci + di, cj + dj

        if can_go(ni, nj):
            return (ni, nj, dir)
        dir = rotate(dir)
    
    return "FAILURE"

# Step 2-2: 오른쪽에 짚을 벽이 있는지
def right_wall_check(ni, nj, dir):
    dis_wall = [1, 0, -1, 0]
    djs_wall = [0, 1, 0, -1]

    di, dj = dis_wall[dir], djs_wall[dir]
    wi, wj = ni + di, nj + dj

    if in_check(wi, wj) and grid[wi][wj] == "#":
        return True

    return False 

# 현재 ci행 cj열, dir 방향을 바라보는 중
# 결과값: (행, 열, 방향, 이동수, 종료 여부). 단 탈출실패는 FAILURE, 탈출성공은 SUCCESS로
def action(ci, cj, dir, turns):
    # print("Action Start: ", ci, cj, dir)
    # Step 1: 바라보는 방향으로 이동 가능?
    result = rotate_until_can_go(ci, cj, dir)

    if result == "FAILURE":
        return (None, None, None, -1, True)
    
    turns += 1
    ni, nj, dir = result 
    # print("Step 1 완료: ", ni, nj, dir)

    # Step 2: 바로 앞 확인
    ## 2-1: 바로 앞이 격자 밖인 경우
    if (not in_check(ni, nj)):
        # print("Step 2-1 완료: ", ni, nj)
        return (None, None, None, turns, True)

    ## 2-2: 해당 방향을 기준으로 오른쪽에 짚을 벽이 있는지 확인
    if right_wall_check(ni, nj, dir):
        # 있으면 ni, nj, dir로 이동
        # print("Step 2-2 완료: ", ni, nj, dir)
        return (ni, nj, dir, turns, False)
    
    ## 2-3: 오른쪽에 짚을 벽이 없으면, 시계방향으로 1번 회전 후 한번 더 이동
    # print("오른쪽에 짚을 벽이 없음: ", ni, nj, dir)
    dir = clock_rotate(dir)
    ni, nj = ni + dis[dir], nj + djs[dir]
    turns += 1
    # print("Step 2-3 완료: ", ni, nj, dir)
    return (ni, nj, dir, turns, False)

def main():
    ci, cj, dir = x, y, 0
    turns = 0
    visited = [[[False] * 4 for _ in range(N + 1)] for _ in range(N + 1)]
    visited[ci][cj][dir] = True

    while True:
        # print(f"{turns}번째 turn")
        ci, cj, dir, turns, finished = action(ci, cj, dir, turns)

        if finished:
            return turns

        # 이미 방문한 곳에 다시 도달하면 실패
        if visited[ci][cj][dir]:
            return -1

        visited[ci][cj][dir] = True

print(main())
        