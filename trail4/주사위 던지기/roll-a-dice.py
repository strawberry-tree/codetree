n, m, r, c = map(int, input().split())
directions = list(input().split())

# Please write your code here.
curr = [6, 1, 5, 2, 4, 3]
grid = [[0] * (m + 1) for _ in range(n + 1)]
grid[r][c] = curr[0]

def in_check(x, y):
    return 1 <= x <= n and 1 <= y <= n

def move(curr, dir):
    if dir == "L":
        new = [curr[4], curr[5], curr[2], curr[3], curr[1], curr[0]]
    elif dir == "R":
        new = [curr[5], curr[4], curr[2], curr[3], curr[0], curr[1]]
    elif dir == "U":
        new = [curr[2], curr[3], curr[1], curr[0], curr[4], curr[5]]
    elif dir == "D":
        new = [curr[3], curr[2], curr[0], curr[1], curr[4], curr[5]]
    return new

curr_r, curr_c = r, c
dir_dict = {"L": (0, -1), "R": (0, 1), "U": (-1, 0), "D": (1, 0)}

for dir in directions:
    dr, dc = dir_dict[dir]
    new_r, new_c = curr_r + dr, curr_c + dc

    if not in_check(new_r, new_c):
        continue

    curr = move(curr, dir)
    grid[new_r][new_c] = curr[0]

    curr_r, curr_c = new_r, new_c

print(sum(sum(row) for row in grid))

