CIA = set(input('Агенты ЦРУ: ').split())
MI6 = set(input('Агенты МИ-6: ').split())
KGB = set(input('Агенты КГБ: ').split())

agents = (CIA & MI6) - KGB

print(f'Двойной агент: {sorted(agents, reverse=True)}')