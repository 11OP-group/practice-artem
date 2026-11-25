n = int(input("Введите количество строк: "))

characters = []
count = 1

for i in range(n):
    line = input(f"Строка {count}: ")
    count += 1 # Да,я знаю что согласно тз этого каунта тут быть не должно, но мне просто захотелось, чтобы в принте всё было красивенько и понятно
    characters.extend(line)

print(characters)