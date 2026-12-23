n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.

def in_check(x, y):
    return 0 <= x < n and 0 <= y < n

# (1단계) temp1: 폭탄 터진 칸은 True, 안 터진 칸은 False
def explode(x, y):
    temp1 = [[False] * n for _ in range(n)] 
    temp1[x][y] = True # 자기 자신은 터짐

    radius = grid[x][y]

    # 상하좌우
    dxs = [-1, 0, 1, 0]
    dys = [0, -1, 0, 1]

    for k in range(1, radius):
        for dx, dy in zip(dxs, dys):
            nx, ny = x + k * dx, y + k * dy

            if not in_check(nx, ny): 
                continue
            temp1[nx][ny] = True
    
    return temp1

# (2단계) 중력에 따라 블록 떨어뜨림
def gravity(temp1):
    temp2 = [[None] * n for _ in range(n)]

    # 각 열에 대해
    for j in range(n):
        # 마지막 행부터 중력 맞게 채워나감
        curr_row = n - 1

        for i in range(n - 1, -1, -1):
            if (not temp1[i][j]):
                temp2[curr_row][j] = grid[i][j]
                curr_row -= 1

    return temp2

# (3단계) 쌍 수 찾기
def find_pairs(temp2):
    # 오른쪽 / 아래쪽이랑 값이 같은지 비교
    dxs = [0, 1]
    dys = [1, 0]

    count = 0

    for x in range(n):
        for y in range(n):
            if temp2[x][y] is None:
                continue

            for dx, dy in zip(dxs, dys):
                nx, ny = x + dx, y + dy
                if not in_check(nx, ny):
                    continue
                if temp2[x][y] == temp2[nx][ny]:
                    count += 1
    
    return count


# i행 j열을 선택해 터뜨림
def explode_and_check(x, y):
    temp1 = explode(x, y)
    temp2 = gravity(temp1)
    count = find_pairs(temp2)
    return count

def main():
    answer = 0
    for x in range(n):
        for y in range(n):
            answer = max(answer, explode_and_check(x, y))
    print(answer)

main()



