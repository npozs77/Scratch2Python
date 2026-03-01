# Generate output for lesson 3.1
import turtle
import random

# Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(3)

# List of fun colors
colors = ["red", "blue", "green", "purple", "orange", "pink", "yellow"]

# Draw 8 lines with surprise colors
for i in range(8):
    t.color(random.choice(colors))
    t.forward(100)
    t.right(45)

# Save the canvas
screen = turtle.Screen()
screen.getcanvas().postscript(file="lesson3.1-output.eps")
print("Output saved to lesson3.1-output.eps")

# Close
turtle.bye()
