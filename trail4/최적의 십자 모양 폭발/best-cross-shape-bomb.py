n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

def in_check(x, y):
    return 0 <= x < n and 0 <= y < n

# 폭탄 터지면 True (x1, y1는 터진 곳/ x2, y2는 확인할 곳)
def explode_check(x1, y1, x2, y2):
    radius = grid[x1][y1]
    check_1 = x1 == x2 and abs(y1 - y2) < radius
    check_2 = y1 == y2 and abs(x1 - x2) < radius
    return check_1 or check_2

# (1단계) 중력에 따라 블록 떨어뜨림
def gravity(ex, ey):
    temp = [[None] * n for _ in range(n)]

    # 각 열에 대해
    for j in range(n):
        # 마지막 행부터 중력 맞게 채워나감
        curr_row = n - 1

        for i in range(n - 1, -1, -1):
            if (not explode_check(ex, ey, i, j)):
                temp[curr_row][j] = grid[i][j]
                curr_row -= 1

    return temp

# (3단계) 쌍 수 찾기
def find_pairs(temp):
    # 오른쪽 / 아래쪽이랑 값이 같은지 비교
    dxs = [0, 1]
    dys = [1, 0]

    count = 0

    for x in range(n):
        for y in range(n):
            if temp[x][y] is None:
                continue

            for dx, dy in zip(dxs, dys):
                nx, ny = x + dx, y + dy
                if not in_check(nx, ny):
                    continue
                if temp[x][y] == temp[nx][ny]:
                    count += 1
    
    return count


# i행 j열을 선택해 터뜨림
def explode_and_check(x, y):
    temp2 = gravity(x, y)
    count = find_pairs(temp2)
    return count

def main():
    answer = 0
    for x in range(n):
        for y in range(n):
            answer = max(answer, explode_and_check(x, y))
    print(answer)

main()



