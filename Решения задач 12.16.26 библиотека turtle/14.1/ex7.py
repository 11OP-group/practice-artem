import turtle

def rhombus(side):
    for i in range(2):
        turtle.left(120)
        turtle.forward(side)
        turtle.left(60)
        turtle.forward(side)

rhombus(100)

turtle.done()