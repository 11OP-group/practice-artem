import turtle

t = turtle.Turtle()
t.speed(0)

def rectangle(width, height):
    for i in range(2):
        turtle.dot(10)
        turtle.forward(width)
        turtle.left(90)
        turtle.dot(10)
        turtle.forward(height)
        turtle.left(90)

rectangle(200, 100)


turtle.done()