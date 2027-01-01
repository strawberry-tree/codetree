from collections import deque
N = int(input())

# Please write your code here.
queue = deque([N])

dist = dict()
dist[N] = 0

# curr에 인접한 new를 큐에 삽입
def push(new, curr):
    queue.append(new)
    dist[new] = dist[curr] + 1

def can_go(new):
    return (new not in dist)

while queue:
    curr = queue.popleft()
    if curr == 1:
        break

    new_list = [curr - 1, curr + 1]

    if curr % 2 == 0:
        new_list.append(curr // 2)
    if curr % 3 == 0:
        new_list.append(curr // 3)

    for new in new_list:
        if not can_go(new):
            continue
        push(new, curr)

answer = dist[1]
print(answer)
    

