# 🎮 Your Own Game!
import turtle
import random

# 🐢 Create a player turtle
player = turtle.Turtle()
player.shape("turtle")
player.color("blue")
player.penup()

# ⭐ Create a star to collect
star = turtle.Turtle()
star.shape("circle")
star.color("gold")
star.penup()
star.goto(random.randint(-200, 200), random.randint(-200, 200))

# 🏆 Score display
score = 0
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0, 260)
score_display.write(f"Stars: {score}", align="center", font=("Arial", 20, "bold"))

# 🏃 Functions to move the player
def move_up():
    player.setheading(90)
    player.forward(20)
    check_star()

def move_down():
    player.setheading(270)
    player.forward(20)
    check_star()

def move_left():
    player.setheading(180)
    player.forward(20)
    check_star()

def move_right():
    player.setheading(0)
    player.forward(20)
    check_star()

# ⭐ Check if player got the star
def check_star():
    global score
    # Check if player is close to star
    if player.distance(star) < 20:
        # Move star to new random position
        star.goto(random.randint(-200, 200), random.randint(-200, 200))
        # Increase score
        score = score + 1
        # Update score display
        score_display.clear()
        score_display.write(f"Stars: {score}", align="center", font=("Arial", 20, "bold"))
        print(f"⭐ Got a star! Total: {score}")

# ⌨️ Connect keys to movement
screen = turtle.Screen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.listen()

# ✨ Keep window open
turtle.done()
