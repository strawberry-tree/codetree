n = int(input())
A = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.
visited = [False] * n
visited[0] = True
visit_order = [0]
INF = float('inf')

def calc_cost():
    cost = 0

    for i in range(n):
        start = visit_order[i]

        if i == n - 1:
            dest = 0
        else:
            dest = visit_order[i + 1]
        this_cost = A[start][dest]

        if this_cost == 0:
            return INF

        cost += A[start][dest]
    
    return cost

# i: 지금까지 방문한 지점 수
def move(i):
    if i >= n:
        return calc_cost()

    answer = INF
    for dest in range(n):
        if not visited[dest]:
            visited[dest] = True
            visit_order.append(dest)
            answer = min(answer, move(i + 1))
            visit_order.pop()
            visited[dest] = False
    return answer

print(move(1))