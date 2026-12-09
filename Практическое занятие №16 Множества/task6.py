department_1 = set(map(int, input('Введите список ID сотруднико первого отдела через пробел: ').split()))
department_2 = set(map(int, input('Введите список ID сотруднико второго отдела через пробел: ').split()))
department_3 = set(map(int, input('Введите список ID сотруднико третьего отдела через пробел: ').split()))

all_ids = set(range(11))

on_the_spot = department_1 | department_2 | department_3
ghosts = all_ids - on_the_spot

print(f'Призраки: {sorted(ghosts)}')