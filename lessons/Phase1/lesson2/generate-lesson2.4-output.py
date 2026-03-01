# Script to generate lesson2.4-output.png showing pattern
import turtle
import time

# Set up screen
screen = turtle.Screen()
screen.setup(600, 600)
screen.bgcolor("white")

# Create turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(0)

# Draw 4 squares in a circle pattern
for i in range(4):
    # Draw a square
    for side in range(4):
        t.forward(100)
        t.right(90)
    # Turn to next position
    t.right(90)

# Hide turtle
t.hideturtle()

# Save the canvas
time.sleep(0.5)
canvas = screen.getcanvas()
canvas.postscript(file="lesson2.4-output.ps")

print("Image saved! Convert .ps to .png using an image converter.")
turtle.done()
