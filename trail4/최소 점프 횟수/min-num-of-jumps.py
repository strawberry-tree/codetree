n = int(input())
num = list(map(int, input().split()))

# Please write your code here.

def jump(c_idx, num_jumps):
    if c_idx >= (n - 1):
       return num_jumps


    answer = float('inf')
    for jump_dist in range(1, num[c_idx] + 1):
        dest = c_idx + jump_dist
        if dest <= n - 1:
            answer = min(answer, jump(dest, num_jumps + 1))
    return answer

result = jump(0, 0)
if result >= float('inf'):
    print(-1)
else:
    print(result)