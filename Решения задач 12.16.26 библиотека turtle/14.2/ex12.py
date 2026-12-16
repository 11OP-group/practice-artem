import turtle

t = turtle.Turtle()
t.speed(0)

side = 20

t.left(90)

for i in range(49):
    t.forward(side)
    t.left(90)
    side += 10

turtle.done()