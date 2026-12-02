message = input().upper()

keypad = {
    '1': '.,?!:',
    '2': 'ABC',
    '3': 'DEF',
    '4': 'GHI',
    '5': 'JKL',
    '6': 'MNO',
    '7': 'PQRS',
    '8': 'TUV',
    '9': 'WXYZ',
    '0': ' '
}

result = []

for character in message:
    for key, letters in keypad.items():
        if character in letters:
            press = letters.index(character) + 1

            result.append(key * press)

            break

print(*result, sep="")