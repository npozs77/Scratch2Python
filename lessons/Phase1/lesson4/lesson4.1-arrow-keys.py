# ⌨️ Arrow Key Movement
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 🏃 Functions to move the turtle
def move_up():
    t.setheading(90)
    t.forward(20)

def move_down():
    t.setheading(270)
    t.forward(20)

def move_left():
    t.setheading(180)
    t.forward(20)

def move_right():
    t.setheading(0)
    t.forward(20)

# ⌨️ Connect keys to movement
screen = turtle.Screen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.listen()

# ✨ Keep window open
turtle.done()
