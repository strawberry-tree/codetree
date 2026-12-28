n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.
total_sum = sum(arr)
max_value = total_sum // 2
dp = [False] * (max_value + 1)
dp[0] = True


for i in range(n):
    value = arr[i]
    for j in range(max_value, -1, -1):
        if j >= value and dp[j - value] is True:
            dp[j] = True

for j in range(max_value, -1, -1):
    if dp[j] is True:
        sum_a = j
        sum_b = total_sum - j
        print(abs(sum_a - sum_b))
        break