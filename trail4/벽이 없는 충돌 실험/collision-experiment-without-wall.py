import sys
from collections import defaultdict

input = sys.stdin.readline

T = int(input())

dxs = {'L': -1, 'R': 1, 'U': 0, 'D': 0}
dys = {'L': 0, 'R': 0, 'U': 1, 'D': -1}

# 범위 벗어나면 절대 충돌 안 함
def in_check(x, y, max_x, min_x, max_y, min_y):
    return min_x <= x <= max_x and min_y <= y <= max_y


# 각 구슬을 이동
def move_marbles(marbles_loc, weights, directions, max_x, min_x, max_y, min_y):
    temp = dict()
    
    result = False
    # 각 구슬에 대해
    for mx, my in marbles_loc:
        m_idx = marbles_loc[(mx, my)]
        m_weight, m_dir = weights[m_idx], directions[m_idx]
        nx, ny = mx + dxs[m_dir], my + dys[m_dir]

        if not in_check(nx, ny, max_x, min_x, max_y, min_y):
            continue

        if (nx, ny) in temp:
            result = True
            orig_idx = temp[(nx, ny)]
            orig_weight = weights[orig_idx]
            if m_weight > orig_weight or (m_weight == orig_weight and m_idx > orig_idx):
                temp[(nx, ny)] = m_idx
        else:
            temp[(nx, ny)] = m_idx

    return temp, result

def main_testcase():
    N = int(input())
    marbles_loc = dict()
    answer = -1

    # 언제까지 탐색해야 하는지를 위해 영역 계산
    min_x, min_y, max_x, max_y = float('inf'), float('inf'), -float('inf'), -float('inf')

    weights = [0] * (N + 1)
    directions = [None] * (N + 1)
    for i in range(N):
        xi, yi, wi, di = input().split()
        xi, yi, wi = 2 * int(xi), 2 * int(yi), int(wi) 
        marbles_loc[(xi, yi)] = i + 1
        weights[i + 1] = wi 
        directions[i + 1] = di
        min_x, min_y = min(min_x, xi), min(min_y, yi)
        max_x, max_y = max(max_x, xi), max(max_y, yi)

    radius = max(abs(max_x - min_x), abs(max_y - min_y))


    for time in range(1, radius + 1):
        marbles_loc, result = move_marbles(marbles_loc, weights, directions, max_x, min_x, max_y, min_y)
        # 충돌이 발생한 경우
        if result:
            answer = time
        if len(marbles_loc) <= 1:
            break

    return answer

for _ in range(T):
    print(main_testcase())
