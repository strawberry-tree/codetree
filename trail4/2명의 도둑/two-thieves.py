n, m, c = map(int, input().split())
weight = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.
max_width = n - m + 1
num_areas = max_width * n

def pick(i, curr_weight, curr_value, sx, sy):
    if i >= m:
        return curr_value

    answer = 0
    added_weight = weight[sx][sy + i]
    added_value = added_weight ** 2

    if curr_weight + added_weight <= c:
        answer = max(answer, pick(i + 1, curr_weight + added_weight, curr_value + added_value, sx, sy))
    answer = max(answer, pick(i + 1, curr_weight, curr_value, sx, sy))

    return answer

def areaid_to_areaxy(area_id):
    x = area_id // max_width
    y = area_id % max_width
    return x, y

# 각 영역별 최댓값 구하기
memo = [[0] * max_width for _ in range(n)]
for sx in range(n):
    for sy in range(max_width):
        memo[sx][sy] = pick(0, 0, 0, sx, sy)

# 두 영역을 골라 비교
# 단, 겹치면 건너뛰기
answer = 0

for i in range(num_areas):
    for j in range(i + 1, num_areas):
        ix, iy = areaid_to_areaxy(i)
        jx, jy = areaid_to_areaxy(j)

        if ix == jx and (jy - iy) < m:
            continue
        answer = max(answer, memo[ix][iy] + memo[jx][jy])

print(answer)
