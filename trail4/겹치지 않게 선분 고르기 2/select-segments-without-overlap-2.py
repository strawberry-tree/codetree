n = int(input())
lines = []
for _ in range(n):
    a, b = map(int, input().split())
    lines.append((a, b))

lines.sort(key= lambda x: (x[0], x[1]))

# Please write your code here.
# a선분의 (x1, x2) / b선분의 (x1, x2)
def overlap(ax1, ax2, bx1, bx2):
    return bx1 <= ax2 and ax1 <= bx2

# i번째 선까지 고려햇을 때, [최대 가능 개수, 그 선들의 첫점, 그 선들의 끝점]
# 어차피 첫점 순서대로 정렬했으니, 사이 비어있는 구간의 선이 올 리가 없음

dp = [[None] * 3 for i in range(n)]
dp[0] = [1, lines[0][0], lines[0][1]]


for i in range(1, n):
    max_value, max_start_point = 1, lines[i][0]

    for j in range(i):
        ax1, ax2 = lines[i]
        value, bx1, bx2 = dp[j]

        if overlap(ax1, ax2, bx1, bx2):
            continue

        new_value = value + 1
        if max_value < new_value:
            max_value = new_value
            max_start_point = bx1
    
    dp[i] = [max_value, max_start_point, ax2]
        
print(max(row[0] for row in dp))
        
