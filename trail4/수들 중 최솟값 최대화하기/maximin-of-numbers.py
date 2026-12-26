n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

# Please write your code here.
visited = [False] * n
chosen_nums = []


def choose(i):
    if i >= n:
        # 색칠 칸 중 최솟값
        return min(chosen_nums)

    answer = 0

    for j in range(n):
        if visited[j]:
            continue
        visited[j] = True
        chosen_nums.append(grid[i][j])
        answer = max(answer, choose(i + 1))
        chosen_nums.pop()
        visited[j] = False

    return answer

print(choose(0))
