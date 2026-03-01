# 🔷 Draw Different Shapes
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 🔢 Change this number to draw different shapes!
# Try 3 (triangle), 4 (square), 5 (pentagon), 6 (hexagon)
sides = 5

# 🔁 Repeat to make the shape
for i in range(sides):
    # 🏃 Move forward
    t.forward(100)
    # 🔄 Turn right
    t.right(360 / sides)

# ✨ Keep window open
turtle.done()
