n = int(input())
x1, x2 = [], []

for _ in range(n):
    a, b = map(int, input().split())
    x1.append(a)
    x2.append(b)

# Please write your code here.
def overlap_check(l1, r1, l2, r2):
    check_a = (l1 <= r2) and (l2 <= r1)
    check_b = (l2 <= r1) and (l1 <= r2)
    return check_a or check_b # True면 겹침

chosen_lines = []

def can_choose(i):
    l2, r2 = x1[i], x2[i]
    for l1, r1 in chosen_lines:
        if overlap_check(l1, r1, l2, r2):
            return False # 겹치는게 있으면 선택 불가
    return True # True면 선택 가능

def choose(i):
    # 종료조건
    if i >= n:
        return len(chosen_lines)
    
    answer = 0

    # i번째 선을 고름
    if can_choose(i):
        chosen_lines.append((x1[i], x2[i]))
        answer = max(answer, choose(i + 1))
        chosen_lines.pop()

    # i번째 선을 고르지 않음
    answer = max(answer, choose(i + 1))

    return answer

print(choose(0))
