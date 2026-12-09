allowed = set(input('Введите разрешённые ID: ').split())
incoming = input('Введите новые ID: ').split()

for user_id in incoming:
    if user_id in allowed:
        print('OK')
    else:
        print('ADDED')
        allowed.add(user_id)

# check = input('Вывести новый список (Y/N)?\n') # если хотите проверить, то снимите комментарий

# if check == 'Y':
#     print(allowed)