# Script to generate lesson2.3-output.png showing different polygons
import turtle
import time

# Set up screen
screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("white")

# Create turtle
t = turtle.Turtle()
t.speed(0)

# Draw multiple polygons
shapes = [
    (3, -300, 150, "Triangle (3)"),
    (4, -100, 150, "Square (4)"),
    (5, 100, 150, "Pentagon (5)"),
    (6, 300, 150, "Hexagon (6)")
]

for sides, x, y, label in shapes:
    # Position turtle
    t.penup()
    t.goto(x, y)
    t.pendown()
    
    # Draw shape
    t.shape("turtle")
    for i in range(sides):
        t.forward(60)
        t.right(360 / sides)
    
    # Write label
    t.penup()
    t.goto(x, y - 100)
    t.write(label, align="center", font=("Arial", 10, "normal"))

# Hide turtle
t.hideturtle()

# Save the canvas
time.sleep(0.5)
canvas = screen.getcanvas()
canvas.postscript(file="lesson2.3-output.ps")

print("Image saved! Convert .ps to .png using an image converter.")
turtle.done()
