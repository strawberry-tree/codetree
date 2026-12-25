n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.
def in_check(x, y):
    return 0 <= x < n and 0 <= y < n

def explode_check(x, y):
    return in_check(x, y) and (not exploded[x][y])

# i = 0: 세로, 1: 십자, 2: X자
def get_dxs_dys(idx):
    if idx == 0:
        dxs = [-2, -1, 0, 1, 2]
        dys = [0, 0, 0, 0, 0]
    elif idx == 1:
        dxs = [-1, 0, 0, 0, 1]
        dys = [0, -1, 0, 1, 0]
    elif idx == 2:
        dxs = [-1, -1, 0, 1, 1]
        dys = [-1, 1, 0, -1, 1]
    return dxs, dys

# 폭탄위치 (x, y) 튜플의 배열 반환
def bomb_positions_scan():
    bomb_positions = []
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 1:
                bomb_positions.append((i, j))
    return bomb_positions

bomb_positions = bomb_positions_scan()
num_bombs = len(bomb_positions)
exploded = [[False] * n for _ in range(n)]

# idx번째 폭탄을 배치
def place_bomb(idx):
    if idx >= num_bombs:
        # 터진 칸의 수
        return sum(sum(row) for row in exploded)

    answer = 0
    cx, cy = bomb_positions[idx]

    # 3가지 폭탄 순회
    for chosen_bomb in range(3):
        # 이번 턴에 터질 칸 구하기
        this_turn_explode = []

        dxs, dys = get_dxs_dys(chosen_bomb)
        for dx, dy in zip(dxs, dys):
            nx, ny = cx + dx, cy + dy

            if explode_check(nx, ny):
                this_turn_explode.append((nx, ny))

        # 모든 폭탄 터뜨리고, 재귀하고, 다시 폭탄 해제처리
        for ex, ey in this_turn_explode:
            exploded[ex][ey] = True

        answer = max(answer, place_bomb(idx + 1))

        for ex, ey in this_turn_explode:
            exploded[ex][ey] = False

    return answer

answer = place_bomb(0)
print(answer)