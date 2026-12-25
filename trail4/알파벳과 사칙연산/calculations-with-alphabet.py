expression = input()

# Please write your code here.

letters = expression[::2]
calcs = expression[1::2]

# 골라야 하는 각 알파벳 (중복 제거)
set_letters = list(set(letters))
num_letters = len(set_letters)

# 백트래킹: 현재 선택된 알파벳별 숫자
chosen_nums = []

# 숫자 조합 기준으로 값을 계산해 반환
def calc():
    letter_to_num = dict()
    for letter, num in zip(set_letters, chosen_nums):
        letter_to_num[letter] = num

    result = letter_to_num[letters[0]]

    for calc, letter in zip(calcs, letters[1:]):
        if calc == "+":
            result += letter_to_num[letter]
        elif calc == "-":
            result -= letter_to_num[letter]
        elif calc == "*":
            result *= letter_to_num[letter]

    return result


# i번째 알파벳 선택
def choose(i):
    if i >= num_letters:
        return calc()
    answer = -float('inf')
    for num in range(1, 5):
        chosen_nums.append(num)
        answer = max(answer, choose(i + 1))
        chosen_nums.pop()
    return answer

print(choose(0))