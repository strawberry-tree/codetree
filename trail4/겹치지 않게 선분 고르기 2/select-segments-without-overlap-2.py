n = int(input())
lines = []
for _ in range(n):
    a, b = map(int, input().split())
    lines.append((a, b))

lines.sort(key= lambda x: (x[0], x[1]))

# Please write your code here.
# a - 뒷 선분의 (x1) / b - 앞 선분의 x2)
def overlap(ax1, bx2):
    return ax1 <= bx2

# i번째 선까지 고려햇을 때
# 어차피 첫점 순서대로 정렬했으니, 사이 비어있는 구간의 선이 올 리가 없음

dp = [1] * n
dp[0] = 1


for i in range(1, n):

    for j in range(i):
        ax1, _ = lines[i]
        _, bx2 = lines[j]

        if overlap(ax1, bx2):
            continue

        dp[i] = max(dp[i], dp[j] + 1)

print(max(dp))
        
