points = {(1,1), (5,5), (0,3)}

# agent = (2,2)

agent = tuple(map(int, input('Введите координаты агента через пробел: ').split()))

nearest = None
min_distance = 100000

for point in points:
    x = point[0] - agent[0]
    y = point[1] - agent[1]

    if x < 0:
        x = -x

    if y < 0:
        y = -y

    distance = x + y

    if distance < min_distance:
        min_distance = distance
        nearest = point

        print(f'Ближайшая точка: {nearest}')
        print(f'Расстояние: {min_distance}')