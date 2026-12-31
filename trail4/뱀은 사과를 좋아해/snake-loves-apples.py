from collections import deque

N, M, K = map(int, input().split())

apples = [[False] * (N + 1) for _ in range(N + 1)]
for _ in range(M):
    xi, yi = map(int, input().split())
    apples[xi][yi] = True

d, p = [], []
for _ in range(K):
    di, pi = input().split()
    d.append(di)
    p.append(int(pi))

# Please write your code here.
# 현재 뱀의 위치: 있으면 True, 없으면 False
snake = [[False] * (N + 1) for _ in range(N + 1)]
snake[1][1] = True

# 꼬리 파악을 위한 queue. 맨 앞이 꼬리 맨 뒤가 머리
tail = deque([(1, 1)])

# 범위 내에 있는지
def in_check(x, y):
    return 1 <= x <= N and 1 <= y <= N

# 해당 방향으로 1칸 이동
# 이동 불가능해 게임 끝나면 False
# 이동 가능하면 True
def move(dir):
    # 현재 머리
    head_x, head_y = tail[-1]
    dx_dict = {'L': 0, 'R': 0, 'U': -1, 'D': 1}
    dy_dict = {'L': -1, 'R': 1, 'U': 0, 'D': 0}

    new_x, new_y = head_x + dx_dict[dir], head_y + dy_dict[dir]

    # 범위를 벗어나면 게임 종료
    if in_check(new_x, new_y) is False:
        return False

    # 사과를 먹으면 기존 꼬리는 남는다.
    if apples[new_x][new_y] is True:
        apples[new_x][new_y] = False
    # 사과가 없으면 기존 꼬리가 사라진다.
    else:
        old_tail_x, old_tail_y = tail.popleft()
        snake[old_tail_x][old_tail_y] = False

    # 아무튼 머리는 이동한다. 그런데 기존 몸과 겹치면 게임 종료
    if snake[new_x][new_y] is True:
        return False

    snake[new_x][new_y] = True
    tail.append((new_x, new_y))

    return True

def simulate():
    # 각 명령에 대해 반복 수행
    time = 0
    for di, pi in zip(d, p):
        for _ in range(pi):
            time += 1
            result = move(di)
            if result is False:
                return time
    return time
        
print(simulate())
