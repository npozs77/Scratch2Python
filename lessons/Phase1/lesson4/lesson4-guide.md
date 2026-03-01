# Lesson 4: Interactive Control Guide

**For Parents & Facilitators**

This guide has 5 short lessons. Each lesson is 5-10 minutes.

---

## Lesson 4.1: Arrow Key Movement

**File:** `lesson4.1-arrow-keys.py`

**Code:**
```python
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
```

**Say:** "Now YOU control the turtle! Use the arrow keys to move it around!"

**Do:**
- Open the file
- Run it
- Click on the turtle window
- Press arrow keys to move the turtle
- Try making a path or pattern

**Celebrate:** "You're controlling it! You're making your own game!"

---

## Lesson 4.2: Change Speed

**File:** `lesson4.2-change-speed.py`

**Code:**
```python
# 🏎️ Change Speed
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 🏎️ Speed variable - try changing this number!
speed = 20

# 🏃 Functions to move the turtle
def move_up():
    t.setheading(90)
    t.forward(speed)

def move_down():
    t.setheading(270)
    t.forward(speed)

def move_left():
    t.setheading(180)
    t.forward(speed)

def move_right():
    t.setheading(0)
    t.forward(speed)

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

**Say:** "Change the speed number to make the turtle move faster or slower!"

**Do:**
- Open the file
- Run it and try the arrow keys
- Change speed to 10 (slower)
- Run again - notice the difference!
- Try speed = 50 (much faster!)

**Celebrate:** "You control how fast it moves! Try different speeds!"

---

## Lesson 4.3: Change Step Size

**File:** `lesson4.3-step-size.py`

**Code:**
```python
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
```

**Say:** "Press + and - keys to make bigger or smaller steps!"

**Do:**
- Open the file
- Run it and use arrow keys
- Press + key to make bigger steps
- Press - key to make smaller steps
- Watch the numbers in the console

**Celebrate:** "You can change the step size while it's running! So cool!"

---

## Lesson 4.4: Draw While Moving

**File:** `lesson4.4-draw-move.py`

**Code:**
```python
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
```

**Say:** "Now you can draw while you move! Press 'd' to draw, 'u' to stop, 'c' to change colors!"

**Do:**
- Open the file
- Run it and use arrow keys to move
- Press 'd' to turn drawing on
- Move around and make a path
- Press 'u' to turn drawing off
- Press 'c' to change colors
- Make your own art!

**Celebrate:** "You're drawing with the keyboard! You made your own art tool!"

---

## Lesson 4.5: Your Own Game

**File:** `lesson4.5-mini-game.py`

**Code:**
```python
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
```

**Say:** "You made a game! Move the turtle to collect the gold stars!"

**Do:**
- Open the file
- Run it
- Use arrow keys to move the turtle
- Try to catch the gold star
- Watch your score go up!
- See how many stars you can collect

**Celebrate:** "YOU MADE A GAME! You're a game maker now!"

---

## Tips for Success

- Go slow. One lesson per day is perfect.
- Let them experiment. Mistakes are fun!
- Celebrate everything. Every run is a win.
- If they're excited, let them play longer.
- If they're tired, stop and come back later.

**Have fun!**
