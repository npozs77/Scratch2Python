# 📏 Change Step Size
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 📏 Step size - how far to move each time
step = 30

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

# 🏎️ Functions to change step size
def bigger_steps():
    global step
    step = step + 5
    print(f"Step size: {step}")

def smaller_steps():
    global step
    if step > 5:
        step = step - 5
    print(f"Step size: {step}")

# ⌨️ Connect keys to movement
screen = turtle.Screen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(bigger_steps, "plus")
screen.onkey(smaller_steps, "minus")
screen.listen()

# ✨ Keep window open
turtle.done()
