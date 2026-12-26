n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.
visited = [False] * n

def choose(i, sum):
    if i >= n:
        return sum

    answer = 0
    for j in range(n):
        if not visited[j]:
            visited[j] = True
            answer = max(answer, choose(i + 1, sum + grid[i][j]))
            visited[j] = False
    return answer

print(choose(0, 0)) 