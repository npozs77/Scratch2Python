# ⭐ Star Patterns
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(6)
t.color("gold")

# ⭐ Draw a 5-pointed star
for i in range(5):
    # 🏃 Move forward
    t.forward(100)
    # 🔄 Turn with special angle for star
    t.right(144)

# 🎨 Move to new position for second star
t.penup()
t.goto(-150, 0)
t.pendown()
t.color("red")

# ⭐ Draw another star with different angle
for i in range(7):
    t.forward(80)
    t.right(154)

# ✨ Keep window open
turtle.done()
