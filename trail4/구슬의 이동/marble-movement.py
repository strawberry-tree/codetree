n, m, t, k = map(int, input().split())

# 0: 비었음, 1 이상: 해당 구슬의 인덱스
grid = [[[] for _ in range (n + 1)] for _ in range(n + 1)]
dict = {}    

for marble_index in range(m):
    ri, ci, di, vi = input().split()
    ri, ci, vi = map(int, [ri, ci, vi])
    grid[ri][ci].append(marble_index + 1)
    dict[marble_index + 1] = [ri, ci, di, vi]

# Please write your code here.
def in_check(x, y):
    return 1 <= x <= n and 1 <= y <= n

# i번째 구슬을 이동
def move_marble(i, temp):
    drs = {'L': 0, 'R': 0, 'U': -1, 'D': 1}
    dcs = {'L': -1, 'R': 1, 'U': 0, 'D': 0}
    flip_dict = {'L': 'R', 'R': 'L', 'U': 'D', 'D': 'U'}

    # 사라진 구슬인 경우
    if i not in dict:
        return
    
    ri, ci, dir_i, vel_i = dict[i]

    # 속도만큼 이동
    for _ in range(vel_i):
        new_ri, new_ci = ri + drs[dir_i], ci + dcs[dir_i]

        # 범위를 벗어나면 방향을 바꾸고 이동
        if not in_check(new_ri, new_ci):
            dir_i = flip_dict[dir_i]
            new_ri, new_ci = ri + drs[dir_i], ci + dcs[dir_i]

        ri, ci = new_ri, new_ci

    # 새로운 위치 및 방향 갱신
    dict[i][0], dict[i][1], dict[i][2] = ri, ci, dir_i
    temp[ri][ci].append(i)

# k개 초과인 칸은 k개만 남김
def leave_only_k(temp):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            marbles = temp[i][j]
            num_marbles = len(marbles)
            if num_marbles <= k:
                continue
            
            # 속도의 역순 -> 번호의 역순
            temp[i][j].sort(key = lambda idx: (-dict[idx][3], -idx))

            for remove_marble in marbles[k:]: 
                del dict[remove_marble]

            temp[i][j] = marbles[:k]


def move_all_marbles():
    temp = [[[] for _ in range (n + 1)] for _ in range(n + 1)]
    for i in range(1, m + 1):
        move_marble(i, temp)
    leave_only_k(temp)
    grid = temp

for _ in range(t):
    move_all_marbles()
answer = len(dict)
print(answer)
