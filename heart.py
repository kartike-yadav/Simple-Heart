import turtle
import math
screen = turtle.Screen()
screen.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.color("red")
n = 90
points = []
for i in range(n):
    a = i * 2 * math.pi / n
    x = 16 * math.sin(a) ** 3
    y = (
        13 * math.cos(a)
        - 5 * math.cos(2 * a)
        - 2 * math.cos(3 * a)
        - math.cos(4 * a)
    )
    points.append((x * 14, y * 14))
tip = (0, -17 * 14)
notch = (0, 5 * 14)
for p in points:
    t.penup()
    t.goto(tip)
    t.pendown()
    t.goto(p)
    t.goto(notch)
for p in points:
    t.penup()
    t.goto(p)
    t.pendown()
    t.goto(points[(points.index(p) + 1) % n])
turtle.done()
