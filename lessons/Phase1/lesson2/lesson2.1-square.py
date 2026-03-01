# 🟦 Draw a Square
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 🔁 Repeat 4 times to make a square
for i in range(4):
    # 🏃 Move forward
    t.forward(100)
    # 🔄 Turn right
    t.right(90)

# ✨ Keep window open
turtle.done()
