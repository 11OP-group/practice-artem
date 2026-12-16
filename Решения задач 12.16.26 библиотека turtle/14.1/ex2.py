import turtle

def triangle(side):
    for i in range(3):
        turtle.forward(side)
        turtle.left(120)

triangle(100)

turtle.done()