numbers = [8, 9, 10, 11] # Исходный список

numbers[1] = 17 # Заменили второй элемент на 17

numbers.extend([4, 5, 6]) # Добавили к списку числа 4, 5, 6

numbers.pop(0) # Удалили первое

numbers.extend(numbers.copy()) # Удвоили, путём добавления самого к себе

numbers.insert(3, 25) # Вставили 25 на место с индексом 3

print(numbers)