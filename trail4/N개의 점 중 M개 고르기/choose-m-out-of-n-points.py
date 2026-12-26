n, m = map(int, input().split())
points = [tuple(map(int, input().split())) for _ in range(n)]

# Please write your code here.
INF = float('inf')
MINF = -float('inf')
result = INF

def calc_dist(x1, x2, y1, y2):
    return (x1 - x2) ** 2 + (y1 - y2) ** 2

# 고른 점들 중에서 2개 점 선택
def get_max_dist():
    answer = MINF
    for i in range(m):
        for j in range(i + 1, m):
            x1, y1 = chosen_spots[i]
            x2, y2 = chosen_spots[j]
            answer = max(answer, calc_dist(x1, x2, y1, y2))

    return answer
    
    
chosen_spots = []

# i번째 원소부터 고려, num_picked개 고름
def choose(i, num_picked):
    if num_picked == m:
        return get_max_dist()

    if (i >= n) or (n - i < m - num_picked):
        return INF

    answer = INF
    for picked_idx in range(i, n):
        px, py = points[picked_idx]
        chosen_spots.append((px, py))
        answer = min(answer, choose(picked_idx + 1, num_picked + 1))
        chosen_spots.pop()

    return answer


print(choose(0, 0))