import turtle

def hexagon(side):
    for i in range (6):
        turtle.forward(side)
        turtle.left(60)

hexagon(100)

turtle.done()