import turtle

t = turtle.Turtle()
t.speed(0)

t.shape('turtle')

def star(str):
    for i in range (12):
        t.penup()
        t.forward(side)
        t.pendown()
        t.stamp()
        t.penup()
        t.backward(side)
        t.left(360/n)

star(100)

turtle.done()