# 💾 Save Your Art!
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(8)

# 🎨 Draw a colorful flower
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
for color in colors:
    t.color(color)
    t.circle(50)
    t.right(60)

# 💾 Save your artwork!
screen = turtle.Screen()
screen.getcanvas().postscript(file="my-artwork.eps")
print("✨ Your art is saved as 'my-artwork.eps'!")

# ✨ Keep window open
turtle.done()
