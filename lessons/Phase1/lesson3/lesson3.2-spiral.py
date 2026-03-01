# 🌀 Spiral Pattern
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(5)
t.color("blue")

# 🌀 Draw a spiral - distance gets bigger each time
distance = 5
for i in range(30):
    # 🏃 Move forward
    t.forward(distance)
    # 🔄 Turn right
    t.right(90)
    # 📏 Make distance bigger
    distance = distance + 5

# ✨ Keep window open
turtle.done()
