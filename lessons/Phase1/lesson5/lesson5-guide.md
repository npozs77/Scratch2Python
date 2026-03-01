# Lesson 5: Game Elements Guide

**For Parents & Facilitators**

This guide has 7 short lessons. Each lesson is 5-10 minutes.

---

## Lesson 5.1: Place a Coin

**File:** `lesson5.1-place-coin.py`

**Code:**
```python
# ⭐ Place a Coin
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

def move_down():
    player.setheading(270)
    player.forward(20)

def move_left():
    player.setheading(180)
    player.forward(20)

def move_right():
    player.setheading(0)
    player.forward(20)

# ⌨️ Connect keys to movement
screen = turtle.Screen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.listen()

# ✨ Keep window open
turtle.done()
```

**Say:** "Let's add something to collect! Move the turtle to the gold coin!"

**Do:**
- Open the file
- Run it
- Use arrow keys to move toward the coin
- Try to reach the gold circle

**Celebrate:** "There's a coin to collect! Let's make it do something next!"

---

## Lesson 5.2: Detect Collision

**File:** `lesson5.2-collision.py`

**Code:**
```python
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
```

**Say:** "Now the coin knows when you touch it! Get close enough and watch what happens!"

**Do:**
- Open the file
- Run it
- Move the turtle close to the coin
- Watch the coin turn red when you're "close enough"
- Look at the message in the console

**Celebrate:** "It knows when you touch it! The coin changed color!"

---

## Lesson 5.3: Increase Score

**File:** `lesson5.3-score.py`

**Code:**
```python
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
```

**Say:** "Now the game remembers your score! Collect coins and watch the number go up!"

**Do:**
- Open the file
- Run it
- Collect the coin - watch the score increase!
- The coin moves to a new spot
- Collect more coins and watch your score grow

**Celebrate:** "The game remembers your score! You're making a real game!"

---

## Lesson 5.4: Multiple Coins

**File:** `lesson5.4-multiple-coins.py`

**Code:**
```python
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
```

**Say:** "Now there are lots of coins to collect! Try to get them all!"

**Do:**
- Open the file
- Run it
- Collect all the coins around the screen
- Watch them disappear when you get them
- Try to get all 5 coins!

**Celebrate:** "You collected them all! You can change the coin positions too!"

---

## Lesson 5.5: Moving Obstacle

**File:** `lesson5.5-moving-obstacle.py`

**Code:**
```python
# 🚧 Moving Obstacle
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
coin.goto(150, 150)

# 🚧 Create a moving obstacle (enemy)
enemy = turtle.Turtle()
enemy.shape("square")
enemy.color("red")
enemy.penup()
enemy.goto(-100, 0)

# 🚧 Enemy movement - try changing these numbers!
enemy_speed = 3
enemy_direction = 1  # 1 = right, -1 = left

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
    check_coin()

def move_down():
    player.setheading(270)
    player.forward(20)
    check_coin()

def move_left():
    player.setheading(180)
    player.forward(20)
    check_coin()

def move_right():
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

# 🚧 Move the enemy back and forth
def move_enemy():
    global enemy_direction
    
    # Move enemy
    enemy.setx(enemy.xcor() + enemy_speed * enemy_direction)
    
    # Turn around at edges
    if enemy.xcor() > 200 or enemy.xcor() < -200:
        enemy_direction = enemy_direction * -1
    
    # Check if enemy hit player
    if player.distance(enemy) < 20:
        player.color("orange")  # Change color when hit
        print("🚧 Watch out for the obstacle!")
    else:
        player.color("blue")  # Back to normal
    
    # Keep moving
    screen.ontimer(move_enemy, 50)

# ⌨️ Connect keys to movement
screen = turtle.Screen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.listen()

# 🚧 Start enemy movement
move_enemy()

# ✨ Keep window open
turtle.done()
```

**Say:** "Now there's a challenge! The red square moves back and forth - avoid it while collecting coins!"

**Do:**
- Open the file
- Run it
- Watch the red square move by itself
- Try to collect coins without touching it
- Notice your turtle turns orange when you touch the obstacle

**Celebrate:** "The obstacle moves by itself! This is getting like a real game!"

---

## Lesson 5.6: Game Over State

**File:** `lesson5.6-game-over.py`

**Code:**
```python
# 🎮 Game Over State
import turtle
import random

# 🎮 Game mode - "playing" or "game_over"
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
    game_over_display.write("GAME OVER!", align="center", font=("Arial", 40, "bold"))
    
    # Hide player
    player.hideturtle()
    
    print(f"🎮 Game Over! Final Score: {score}")

# ⌨️ Connect keys to movement
screen = turtle.Screen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.listen()

# 🚧 Start enemy movement
move_enemy()

# ✨ Keep window open
turtle.done()
```

**Say:** "Now the game has different modes! When you touch the obstacle, the game stops and shows GAME OVER!"

**Do:**
- Open the file
- Run it
- Try to collect coins
- Touch the red obstacle on purpose
- Watch the game switch to "game over" mode
- See the big GAME OVER message

**Celebrate:** "The game knows when it's over! It has different modes now!"

---

## Lesson 5.7: Reset and Play Again

**File:** `lesson5.7-reset.py`

**Code:**
```python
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
```

**Say:** "Now you can play again! When the game is over, press R to reset everything and start fresh!"

**Do:**
- Open the file
- Run it
- Play until you hit the obstacle
- See the game over message
- Press R to reset
- Watch everything go back to the start
- Play again!

**Celebrate:** "YOU MADE A COMPLETE GAME! You can play it over and over!"

---

## Tips for Success

- Go slow. One lesson per day is perfect.
- Let them experiment. Mistakes are fun!
- Celebrate everything. Every run is a win.
- If they're excited, let them play longer.
- If they're tired, stop and come back later.

**Have fun!**
