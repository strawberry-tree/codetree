n = int(input())
grid = [list(input()) for _ in range(n)]

# Please write your code here.
total_coins = 0
INF = float('inf')
coin_list = [] # 결번이 있을 수 있음에 유의

for i in range(n):
    for j in range(n):
        if grid[i][j] == 'S':
            coin_list.append((0, i, j))
        elif grid[i][j] == 'E':
            end_point = (i, j)
        elif grid[i][j] != '.':
            coin_list.append((int(grid[i][j]), i, j))
            total_coins += 1

coin_list.sort()


def get_dist(curr, dest):
    _, x1, y1 = coin_list[curr]

    if dest == 'E':
        x2, y2 = end_point
    else:
        _, x2, y2 = coin_list[dest]

    return abs(x1 - x2) + abs(y1 - y2)

# curr_idx에서 이동, 먹은 동전 수 num_coins, 현재까지 거리 dist
# 시작점은 curr_idx, 이후 동전은 1, 2, 3... (결번이 있을 시 동전 숫자랑은 다를 수 있음)
def move(curr_idx, num_coins, dist):

    # 남은 동전 수가 더 먹어야 하는 동전 수보다 부족할 때
    if total_coins - curr_idx < (3 - num_coins):
        return INF

    # 동전이 3개 이상인 경우, 시행을 끝낼 수 있으니 answer 기본값은 종료지점까지
    if num_coins >= 3:
        answer = dist + get_dist(curr_idx, 'E')
    else:
        answer = INF

    for next_idx in range(curr_idx + 1, total_coins + 1):
        new_dist = dist + get_dist(curr_idx, next_idx)
        answer = min(answer, move(next_idx, num_coins + 1, new_dist))

    return answer

# 출발점에서 동전 0개, 이동
result = move(0, 0, 0)
if result >= INF:
    print(-1)
else:
    print(result)