n, m = map(int, input().split())
points = [tuple(map(int, input().split())) for _ in range(n)]

# Please write your code here.
INF = float('inf')
MINF = -float('inf')
result = INF

def calc_dist(x1, x2, y1, y2):
    return (x1 - x2) ** 2 + (y1 - y2) ** 2


compare_two_spots = []
# i번째 원소부터 고려, num_picked개 고름
def get_max_dist(i, num_picked):
    if num_picked == 2:
        x1, y1 = compare_two_spots[0]
        x2, y2 = compare_two_spots[1]
        return calc_dist(x1, x2, y1, y2)

    if (i >= m) or (m - i < 2 - num_picked):
        return MINF

    answer = MINF
    for picked_idx in range(i, m):
        px, py = chosen_spots[picked_idx]
        compare_two_spots.append((px, py))
        answer = max(answer, get_max_dist(picked_idx + 1, num_picked + 1))
        compare_two_spots.pop()

    return answer
    
chosen_spots = []

# i번째 원소부터 고려, num_picked개 고름
def choose(i, num_picked):
    if num_picked == m:
        return get_max_dist(0, 0)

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