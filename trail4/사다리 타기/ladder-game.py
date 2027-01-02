n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]

# Please write your code here.

# 사다리용 배열 초기 설정
edges.sort(key = lambda x: x[1])

def get_ladder_result(picked_edges):
    result = [i for i in range(n + 1)]
    for idx, _ in picked_edges:
        result[idx], result[idx + 1] = result[idx + 1], result[idx]
    return result

# 모든 가로줄이 다 있을때 결과
all_line_result = get_ladder_result(edges)

picked_edges = []

# i번째 가로줄을 고를지 말지 말지 
def pick_edge(i):
    # 모든 가로줄을 고려한 경우
    if i >= m:
        result = get_ladder_result(picked_edges)
        if result == all_line_result:
            return len(picked_edges)
        return float('inf')

    answer = m

    # i번째 가로줄을 없앤 경우
    picked_edges.append(edges[i])
    answer = min(answer, pick_edge(i + 1))
    picked_edges.pop()

    # i번째 가로줄을 놔둔 경우
    answer = min(answer, pick_edge(i + 1))

    return answer

print(pick_edge(0))        
