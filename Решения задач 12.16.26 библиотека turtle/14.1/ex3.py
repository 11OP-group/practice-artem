import turtle

def square(side):
    for i in range (4):
        turtle.forward(side)
        turtle.left(90)

turtle.left(25)

for i in range(3):
    square(100)
    turtle.left(20)

turtle.done()