import turtle

t = turtle.Turtle()
t.speed(0)

def star(side):
    for i in range(12):
        t.forward(side)
        t.backward(side)
        t.left(30)

star(100)

turtle.done()