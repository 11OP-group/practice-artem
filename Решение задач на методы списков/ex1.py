prices_str = '100 50 200 150 75 300'

# 1. Разбить строку
prices = prices_str.split()

# 2. Преобразовать в числа
prices = [int(i) for i in prices]

# 3. Удалить самый дорогой
prices.remove(max(prices))

# 4. Добавить товар со скидкой
prices.append(int(max(prices) * 0.5))

# 5. Сортировка
prices.sort()

# 6. Вывод через запятую
result = ', '.join(str(n) for n in prices)
print(result)

# 7. Вывести среднюю
print(f"Средняя цена: {sum(prices) / len(prices)}")