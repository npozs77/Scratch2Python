# 🔺 Draw a Triangle
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 🔁 Repeat 3 times to make a triangle
for i in range(3):
    # 🏃 Move forward
    t.forward(100)
    # 🔄 Turn right
    t.right(120)

# ✨ Keep window open
turtle.done()
