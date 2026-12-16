import turtle

def square(side):
    for i in range (4):
        turtle.forward(side)
        turtle.left(90)


for i in range(4):
    square(100)
    turtle.left(90)

turtle.left(45)

for i in range(4):
    square(100)
    turtle.left(90)

turtle.done()