from re import match

n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]

# Please write your code here.

# 사다리용 배열 초기 설정
max_height = max(bi for _, bi in edges)
ladder = [[0] * (max_height + 1) for _ in range(n + 1)]

def put_ladder(ai, bi):
    ladder[ai][bi] = ai + 1
    ladder[ai + 1][bi] = ai

def remove_ladder(ai, bi):
    ladder[ai][bi] = 0
    ladder[ai + 1][bi] = 0

def go_down_ladder(start_i):
    curr_i = start_i
    for j in range(1, max_height + 1):
        dest = ladder[curr_i][j]
        if dest != 0:
            curr_i = dest
    return curr_i

def get_ladder_result():
    result = []
    for start_i in range(1, n + 1):
        result.append(go_down_ladder(start_i))
    return result

for ai, bi in edges:
    put_ladder(ai, bi)

# 모든 가로줄이 다 있을때 결과
all_line_result = get_ladder_result()

# i번째 가로줄을 없앨지 말지 
def pick_edge(i, remaining_edges):
    # 모든 가로줄을 고려한 경우
    if i >= m:
        result = get_ladder_result()
        if result == all_line_result:
            return remaining_edges
        return float('inf')

    answer = m

    # i번째 가로줄을 없앤 경우
    ai, bi = edges[i]
    remove_ladder(ai, bi)
    answer = min(answer, pick_edge(i + 1, remaining_edges - 1))
    put_ladder(ai, bi)

    # i번째 가로줄을 놔둔 경우
    answer = min(answer, pick_edge(i + 1, remaining_edges))

    return answer

print(pick_edge(0, m))        
