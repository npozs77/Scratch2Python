# 🏎️ Speed Control
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 🐌 Slow speed (1 is slowest)
t.speed(1)
t.color("blue")
for i in range(4):
    t.forward(50)
    t.right(90)

# 🏃 Medium speed
t.speed(5)
t.color("green")
for i in range(4):
    t.forward(50)
    t.right(90)

# 🏎️ Fast speed (10 is fastest)
t.speed(10)
t.color("red")
for i in range(4):
    t.forward(50)
    t.right(90)

# ⚡ Super fast! (0 is instant)
t.speed(0)
t.color("purple")
for i in range(4):
    t.forward(50)
    t.right(90)

# ✨ Keep window open
turtle.done()
