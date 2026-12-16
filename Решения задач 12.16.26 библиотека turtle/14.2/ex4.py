import turtle

t = turtle.Turtle()
t.speed(0)

t.shape('turtle')

def star(side, n):
    for i in range (n):
        t.penup()
        t.forward(side)
        t.pendown()
        t.stamp()
        t.penup()
        t.backward(side)
        t.left(360/n)

star(100, 10)

turtle.done()