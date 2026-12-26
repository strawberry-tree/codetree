n = int(input())
num = list(map(int, input().split()))

# Please write your code here.
total_sum = sum(num)
INF = float('inf')

def calc(half_sum):
    rest_half_sum = total_sum - half_sum
    return abs(half_sum - rest_half_sum)

# i번째 원소부터 고려, 현재까지 picked개 고름, 합은 curr
def choose(i, picked, curr):
    if picked == n:
        return calc(curr)

    # 더 이상 고를 수 없음
    if (i >= 2 * n) or ((2 * n - i) < (n - picked)):
        return INF
    
    answer = INF
    # j번째 원소를 선택
    for j in range(i, 2 * n):
        answer = min(answer, choose(j + 1, picked + 1, curr + num[j]))
    
    return answer

print(choose(0, 0, 0))
