numbers = []

for n in input("Введите список чисел через пробел, чтобы узнать сколько в нём пар:\n").split():
    numbers.append(int(n))

pairs = 0

for first_num in range(len(numbers)):
    for second_num in range(first_num + 1, len(numbers)):
        if numbers[first_num] == numbers[second_num]:
            pairs += 1

print(f"Пар в вашем списке: {pairs}")