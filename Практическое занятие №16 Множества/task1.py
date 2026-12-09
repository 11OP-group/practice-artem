cipher = set(input('Перехваченная шифровка: ').split(' '))

print(f'Количество уникальных слов: {len(cipher)}')
print(f'Слова: {sorted(cipher)}')
