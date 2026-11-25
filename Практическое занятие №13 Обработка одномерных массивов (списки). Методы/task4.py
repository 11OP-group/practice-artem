ip = input("Введите IP-адрес для проверки: ")

parts = ip.split(".")

correct_ip = True

if len(parts) != 4:
    correct_ip = False
else:
    for part in parts:
        if int(part) < 0 or int(part) > 255:
            correct_ip = False
            break

if correct_ip:
    print("ДА")
else:
    print("НЕТ")