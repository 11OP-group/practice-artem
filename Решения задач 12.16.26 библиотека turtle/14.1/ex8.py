import turtle

t = turtle.Turtle()
t.speed(0)

def rhombus(side):
    for i in range(2):
        t.left(120)
        t.forward(side)
        t.left(60)
        t.forward(side)

t.left(30)

for i in range(10):
    rhombus(100)
    t.left(36)

turtle.done()