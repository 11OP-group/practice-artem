import turtle

t = turtle.Turtle()
t.speed(0)

def star(side):
    for i in range(5):
        t.forward(side)
        t.right(144)

star(100)

turtle.done()