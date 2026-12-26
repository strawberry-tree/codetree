n = int(input())
num = [list(map(int, input().split())) for _ in range(n)]
move_dir = [list(map(int, input().split())) for _ in range(n)]
r, c = map(int, input().split())

# Please write your code here.
dxs = [None, -1, -1, 0, 1, 1, 1, 0, -1]
dys = [None, 0, 1, 1, 1, 0, -1, -1, -1]

def in_check(x, y):
    return 0 <= x < n and 0 <= y < n

# 현 위치 cx, cy / 지금까지 이동횟수 i
def move(cx, cy, i):
    c_num = num[cx][cy]
    c_dir = move_dir[cx][cy]
    dx, dy = dxs[c_dir], dys[c_dir]

    answer = i # 더 이상 이동 불가능한 경우 i회 반환
    move_count = 1

    while True:
        nx, ny = cx + move_count * dx, cy + move_count * dy
        
        if not in_check(nx, ny):
            break
        
        if num[nx][ny] > c_num:
            answer = max(answer, move(nx, ny, i + 1))

        move_count += 1

    return answer

print(move(r - 1, c - 1, 0))