import turtle

t = turtle.Turtle()
t.speed(0)

side = 50

def square(square_side):
    for i in range (4):
        t.forward(square_side)
        t.left(90)

t.left(90)

for i in range(31):
    square(side)
    side += 10

turtle.done()