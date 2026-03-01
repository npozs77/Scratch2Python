# 🎨 Pattern Review - Combine Shapes!
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(0)  # Fast drawing

# 🔁 Draw 4 squares in a circle pattern
for i in range(4):
    # 🟦 Draw a square
    for side in range(4):
        t.forward(100)
        t.right(90)
    # 🔄 Turn to next position
    t.right(90)

# ✨ Keep window open
turtle.done()
