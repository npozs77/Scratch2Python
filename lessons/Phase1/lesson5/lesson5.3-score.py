# 🏆 Increase Score
import turtle
import random

# 🐢 Create a player turtle
player = turtle.Turtle()
player.shape("turtle")
player.color("blue")
player.penup()

# ⭐ Create a coin
coin = turtle.Turtle()
coin.shape("circle")
coin.color("gold")
coin.penup()
coin.goto(100, 100)

# 🏆 Score - a remembered value!
score = 0

# 🏆 Score display
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0, 260)
score_display.write(f"Score: {score}", align="center", font=("Arial", 20, "bold"))

# 🏃 Functions to move the player
def move_up():
    player.setheading(90)
    player.forward(20)
    check_collision()

def move_down():
    player.setheading(270)
    player.forward(20)
    check_collision()

def move_left():
    player.setheading(180)
    player.forward(20)
    check_collision()

def move_right():
    player.setheading(0)
    player.forward(20)
    check_collision()

# 💥 Check if player got the coin
def check_collision():
    global score
    # If player is close to coin
    if player.distance(coin) < 20:
        # Move coin to new random position
        coin.goto(random.randint(-200, 200), random.randint(-200, 200))
        # Increase score by 1
        score = score + 1
        # Update score display
        score_display.clear()
        score_display.write(f"Score: {score}", align="center", font=("Arial", 20, "bold"))
        print(f"🏆 Score: {score}")

# ⌨️ Connect keys to movement
screen = turtle.Screen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.listen()

# ✨ Keep window open
turtle.done()
