import turtle

t = turtle.Turtle()
t.speed(0)

for i in range(11):
    turtle.dot(25)
    turtle.penup()
    turtle.forward(30)
    turtle.pendown()

turtle.done()