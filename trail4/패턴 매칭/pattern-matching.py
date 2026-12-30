s = input()
p = input()

# Please write your code here.
p_list = []
len_p = len(p)
p_idx = 0

while p_idx < len_p:
    if p_idx < len_p - 1 and p[p_idx + 1] == '*':
        p_list.append(p[p_idx:p_idx+2])
        p_idx += 2
    else:
        p_list.append(p[p_idx])
        p_idx += 1

N = len(s)
M = len(p_list)
s = " " + s
p_list = [None] + p_list


dp = [[False] * (M + 1) for _ in range(N + 1)]
dp[0][0] = True

for j in range(1, M + 1):
    pattern = p_list[j]
    if len(pattern) >= 2:
        dp[0][j] = dp[0][j - 1]

for i in range(1, N + 1):
    for j in range(1, M + 1):
        pattern = p_list[j]

        # 일반 letter일 때
        if len(pattern) == 1 and pattern != '.':
            if pattern == s[i] and dp[i - 1][j - 1] is True:
                dp[i][j] = True

        # 일반 letter + asterisk일 때
        elif len(pattern) == 2 and pattern[0] != '.':
            # if pattern[0] == s[i] and (dp[i - 1][j - 1] is True or dp[i - 1][j] is True or dp[i][j - 1] is True):
            if pattern[0] == s[i] and (dp[i - 1][j - 1] is True or dp[i - 1][j] is True):
                dp[i][j] = True
            elif dp[i][j - 1] is True:
                dp[i][j] = True

        # wild card일 때
        elif pattern == '.':
            if dp[i - 1][j - 1] is True:
                dp[i][j] = True

        # wild card + asterisk 일 때
        elif pattern == ".*":
            if dp[i - 1][j - 1] is True or dp[i - 1][j] is True or dp[i][j - 1] is True:
                dp[i][j] = True

answer = dp[N][M]

if answer is True:
    print("true")
else:
    print("false")