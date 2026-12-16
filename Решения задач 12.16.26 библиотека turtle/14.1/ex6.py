import turtle

def start_hexagon(side):
    for angles in range (6):
        turtle.forward(side)
        turtle.left(60)

def hexagon(side):
    for angles in range (5):
        turtle.forward(side)
        turtle.left(60)

start_hexagon(100)

turtle.right(120)

for i in range(6):
    hexagon(100)
    turtle.right(240)

turtle.done()