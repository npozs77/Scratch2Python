# 💥 Detect Collision
import turtle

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

# 💥 Check if player is close enough to coin
def check_collision():
    # If player is close to coin (less than 20 pixels away)
    if player.distance(coin) < 20:
        coin.color("red")  # Change coin color when touched!
        print("💥 You got the coin!")

# ⌨️ Connect keys to movement
screen = turtle.Screen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.listen()

# ✨ Keep window open
turtle.done()
