import turtle

t = turtle.Turtle()
t.speed(0)

t.dot(20)

n = int(input("Введите количество лучей паутины: "))

def arrow():
    t.right(90)
    t.forward(20)
    for i in range(2):
        t.left(120)
        t.forward(40)
    t.left(120)
    t.forward(20)
    t.right(270)

def star(side, n):
    for i in range (n):
        t.forward(side)
        arrow()
        t.backward(side)
        t.left(360/n)

star(200, n)

turtle.done()