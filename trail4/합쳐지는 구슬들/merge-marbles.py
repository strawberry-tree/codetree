n, m, t = map(int, input().split())

r = []
c = []
d = []
w = []

for _ in range(m):
    ri, ci, di, wi = input().split()
    r.append(int(ri))
    c.append(int(ci))
    d.append(di)
    w.append(int(wi))

# Please write your code here.
alive = [True] * m # 해당 구슬이 사라지면 False 처리

# 격자 안에 있는지
def in_check(r, c):
    return 1 <= r <= n and 1 <= c <= n

# 격자 안에 없으면 반대방향으로
def flip(dir):
    flip_dict = {"L": "R", "R": "L", "U": "D", "D": "U"}
    return flip_dict[dir]

# 모든 구슬 이동 (충돌은 일단 고려하지 않음)
def move_marbles():
    drs = {"L": 0, "R": 0, "U": -1, "D": 1}
    dcs = {"L": -1, "R": 1, "U": 0, "D": 0}
    
    for i in range(m):
        if not alive[i]:
            continue
        
        curr_r, curr_c, curr_d = r[i], c[i], d[i]
        dr, dc = drs[curr_d], dcs[curr_d]
        new_r, new_c = curr_r + dr, curr_c + dc

        if in_check(new_r, new_c):
            r[i], c[i] = new_r, new_c
        else:
            d[i] = flip(curr_d)

# 중복 구슬 합침
def remove_duplicates():
    temp = [[None] * (n + 1) for _ in range(n + 1)]
    for i in range(m):
        if not alive[i]:
            continue
        ri, ci = r[i], c[i]
        kill_marble = temp[ri][ci]

        # 겹치는 경우, 기존 구슬은 사망 처리, 새 구슬에 무게 갱신
        if kill_marble is not None:
            alive[kill_marble] = False
            w[i] += w[kill_marble]
        temp[ri][ci] = i

# 1초에 이루어지는 동작
def action():

    for _ in range(t):
        # 모든 구슬 이동
        move_marbles()

        # 중복 구슬 합침
        remove_duplicates()

    # 구슬 개수 및 최대 무게
    num_marbles = 0
    max_weight = 0

    for i in range(m):
        if not alive[i]:
            continue
        num_marbles += 1
        max_weight = max(max_weight, w[i])

    print(num_marbles, max_weight)
action()