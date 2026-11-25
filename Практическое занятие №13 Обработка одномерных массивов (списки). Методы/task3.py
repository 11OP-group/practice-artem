path = input("Укажите путь к файлу: ")

parts = path.split("\\")

print("\nЭлементы пути:")

for part in parts:
    print(part)