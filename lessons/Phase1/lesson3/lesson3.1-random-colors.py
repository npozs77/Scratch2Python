# 🎨 Surprise Colors!
import turtle
import random

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(3)

# 🎨 List of fun colors
colors = ["red", "blue", "green", "purple", "orange", "pink", "yellow"]

# 🔁 Draw 8 lines with surprise colors
for i in range(8):
    # 🎨 Pick a surprise color!
    t.color(random.choice(colors))
    # 🏃 Move forward
    t.forward(100)
    # 🔄 Turn
    t.right(45)

# ✨ Keep window open
turtle.done()
