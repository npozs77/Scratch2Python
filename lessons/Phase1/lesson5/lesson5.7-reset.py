# 🔄 Reset and Play Again
import turtle
import random

# 🎮 Game mode
game_mode = "playing"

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
coin.goto(150, 150)

# 🚧 Create a moving obstacle
enemy = turtle.Turtle()
enemy.shape("square")
enemy.color("red")
enemy.penup()
enemy.goto(-100, 0)
enemy_speed = 3
enemy_direction = 1

# 🏆 Score
score = 0
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0, 260)
score_display.write(f"Score: {score}", align="center", font=("Arial", 20, "bold"))

# 🎮 Game over message
game_over_display = turtle.Turtle()
game_over_display.hideturtle()
game_over_display.penup()
game_over_display.goto(0, 0)

# 🏃 Functions to move the player
def move_up():
    if game_mode == "playing":
        player.setheading(90)
        player.forward(20)
        check_coin()

def move_down():
    if game_mode == "playing":
        player.setheading(270)
        player.forward(20)
        check_coin()

def move_left():
    if game_mode == "playing":
        player.setheading(180)
        player.forward(20)
        check_coin()

def move_right():
    if game_mode == "playing":
        player.setheading(0)
        player.forward(20)
        check_coin()

# 💥 Check if player got the coin
def check_coin():
    global score
    if player.distance(coin) < 20:
        coin.goto(random.randint(-200, 200), random.randint(-200, 200))
        score = score + 1
        score_display.clear()
        score_display.write(f"Score: {score}", align="center", font=("Arial", 20, "bold"))
        print(f"⭐ Score: {score}")

# 🚧 Move the enemy
def move_enemy():
    global enemy_direction, game_mode
    
    if game_mode == "playing":
        # Move enemy
        enemy.setx(enemy.xcor() + enemy_speed * enemy_direction)
        
        # Turn around at edges
        if enemy.xcor() > 200 or enemy.xcor() < -200:
            enemy_direction = enemy_direction * -1
        
        # Check if enemy hit player
        if player.distance(enemy) < 20:
            game_over()
    
    # Keep moving
    screen.ontimer(move_enemy, 50)

# 🎮 Game over!
def game_over():
    global game_mode
    game_mode = "game_over"
    
    # Show game over message
    game_over_display.color("red")
    game_over_display.write("GAME OVER!\nPress R to play again", align="center", font=("Arial", 30, "bold"))
    
    # Hide player
    player.hideturtle()
    
    print(f"🎮 Game Over! Final Score: {score}")
    print("Press R to reset and play again!")

# 🔄 Reset the game
def reset_game():
    global game_mode, score, enemy_direction
    
    if game_mode == "game_over":
        # Reset game mode
        game_mode = "playing"
        
        # Reset score
        score = 0
        score_display.clear()
        score_display.write(f"Score: {score}", align="center", font=("Arial", 20, "bold"))
        
        # Reset player
        player.goto(0, 0)
        player.showturtle()
        player.color("blue")
        
        # Reset coin
        coin.goto(150, 150)
        
        # Reset enemy
        enemy.goto(-100, 0)
        enemy_direction = 1
        
        # Clear game over message
        game_over_display.clear()
        
        print("🔄 Game reset! Let's play again!")

# ⌨️ Connect keys to movement
screen = turtle.Screen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(reset_game, "r")
screen.listen()

# 🚧 Start enemy movement
move_enemy()

# ✨ Keep window open
turtle.done()
