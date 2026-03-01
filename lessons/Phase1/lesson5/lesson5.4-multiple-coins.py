# ⭐ Multiple Coins
import turtle

# 🐢 Create a player turtle
player = turtle.Turtle()
player.shape("turtle")
player.color("blue")
player.penup()

# ⭐ Create multiple coins
coins = []

# Coin positions - try changing these numbers!
coin_positions = [
    (100, 100),
    (-100, 100),
    (100, -100),
    (-100, -100),
    (0, 150)
]

# Create a coin at each position
for position in coin_positions:
    coin = turtle.Turtle()
    coin.shape("circle")
    coin.color("gold")
    coin.penup()
    coin.goto(position[0], position[1])
    coins.append(coin)

# 🏆 Score
score = 0
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0, 260)
score_display.write(f"Score: {score}", align="center", font=("Arial", 20, "bold"))

# 🏃 Functions to move the player
def move_up():
    player.setheading(90)
    player.forward(20)
    check_coins()

def move_down():
    player.setheading(270)
    player.forward(20)
    check_coins()

def move_left():
    player.setheading(180)
    player.forward(20)
    check_coins()

def move_right():
    player.setheading(0)
    player.forward(20)
    check_coins()

# 💥 Check if player got any coins
def check_coins():
    global score
    # Check each coin
    for coin in coins:
        # If player is close to this coin and coin is visible
        if player.distance(coin) < 20 and coin.isvisible():
            # Hide the coin
            coin.hideturtle()
            # Increase score
            score = score + 1
            # Update score display
            score_display.clear()
            score_display.write(f"Score: {score}", align="center", font=("Arial", 20, "bold"))
            print(f"⭐ Got a coin! Score: {score}")

# ⌨️ Connect keys to movement
screen = turtle.Screen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.listen()

# ✨ Keep window open
turtle.done()
