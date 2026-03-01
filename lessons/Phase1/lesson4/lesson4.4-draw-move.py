# 🎨 Draw While Moving
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.color("blue")
t.pensize(3)

# 📏 Step size
step = 20

# 🏃 Functions to move the turtle
def move_up():
    t.setheading(90)
    t.forward(step)

def move_down():
    t.setheading(270)
    t.forward(step)

def move_left():
    t.setheading(180)
    t.forward(step)

def move_right():
    t.setheading(0)
    t.forward(step)

# 🎨 Functions to control drawing
def pen_down():
    t.pendown()
    print("✏️ Drawing ON")

def pen_up():
    t.penup()
    print("✏️ Drawing OFF")

def change_color():
    colors = ["red", "blue", "green", "purple", "orange", "pink"]
    import random
    t.color(random.choice(colors))
    print(f"🎨 Color changed!")

# ⌨️ Connect keys to movement and drawing
screen = turtle.Screen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(pen_down, "d")
screen.onkey(pen_up, "u")
screen.onkey(change_color, "c")
screen.listen()

# ✨ Keep window open
turtle.done()
