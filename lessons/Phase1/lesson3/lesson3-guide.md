# Lesson 3: Creative Expression Guide

**For Parents & Facilitators**

This guide has 5 short lessons. Each lesson is 5-10 minutes.

---

## Lesson 3.1: Random Colors

**File:** `lesson3.1-random-colors.py`

**Code:**
```python
# 🎨 Surprise Colors!
import turtle
import random

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(3)

# 🎨 List of fun colors
colors = ["red", "blue", "green", "purple", "orange", "pink", "yellow"]

# 🔁 Draw 8 lines with surprise colors
for i in range(8):
    # 🎨 Pick a surprise color!
    t.color(random.choice(colors))
    # 🏃 Move forward
    t.forward(100)
    # 🔄 Turn
    t.right(45)

# ✨ Keep window open
turtle.done()
```

**Say:** "Every time you run this, the colors will be different! It's a surprise!"

**Do:**
- Open the file
- Run it and watch the colorful pattern
- Run it again - different colors!
- Try adding more colors to the list

**Celebrate:** "Every time is different! You made surprise art!"

---

## Lesson 3.2: Spiral Patterns

**File:** `lesson3.2-spiral.py`

**Code:**
```python
# 🌀 Spiral Pattern
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(5)
t.color("blue")

# 🌀 Draw a spiral - distance gets bigger each time
distance = 5
for i in range(30):
    # 🏃 Move forward
    t.forward(distance)
    # 🔄 Turn right
    t.right(90)
    # 📏 Make distance bigger
    distance = distance + 5

# ✨ Keep window open
turtle.done()
```

**Say:** "Watch the lines get longer and longer - it makes a spiral!"

**Do:**
- Open the file
- Run it and watch the spiral grow
- Change the starting distance (try 10 instead of 5)
- Change how much it grows (try + 3 or + 10)

**Celebrate:** "You made a spiral! It grows bigger and bigger!"

---

## Lesson 3.3: Star Patterns

**File:** `lesson3.3-stars.py`

**Code:**
```python
# ⭐ Star Patterns
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(6)
t.color("gold")

# ⭐ Draw a 5-pointed star
for i in range(5):
    # 🏃 Move forward
    t.forward(100)
    # 🔄 Turn with special angle for star
    t.right(144)

# 🎨 Move to new position for second star
t.penup()
t.goto(-150, 0)
t.pendown()
t.color("red")

# ⭐ Draw another star with different angle
for i in range(7):
    t.forward(80)
    t.right(154)

# ✨ Keep window open
turtle.done()
```

**Say:** "Different angles make different stars! Try changing the numbers."

**Do:**
- Open the file
- Run it and see two different stars
- Change the angle (try 140, 150, 160)
- Change how many points (change range(5) to range(6))

**Celebrate:** "You're making stars! Each angle makes a different shape!"

---

## Lesson 3.4: Speed Control

**File:** `lesson3.4-speed.py`

**Code:**
```python
# 🏎️ Speed Control
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 🐌 Slow speed (1 is slowest)
t.speed(1)
t.color("blue")
for i in range(4):
    t.forward(50)
    t.right(90)

# 🏃 Medium speed
t.speed(5)
t.color("green")
for i in range(4):
    t.forward(50)
    t.right(90)

# 🏎️ Fast speed (10 is fastest)
t.speed(10)
t.color("red")
for i in range(4):
    t.forward(50)
    t.right(90)

# ⚡ Super fast! (0 is instant)
t.speed(0)
t.color("purple")
for i in range(4):
    t.forward(50)
    t.right(90)

# ✨ Keep window open
turtle.done()
```

**Say:** "Watch how the turtle draws at different speeds!"

**Do:**
- Open the file
- Run it and watch: slow, medium, fast, super fast!
- Change speeds: try 1, 3, 5, 7, 10, or 0
- Make your own pattern with different speeds

**Celebrate:** "You control how fast it draws! Speed 0 is like lightning!"

---

## Lesson 3.5: Save Your Art

**File:** `lesson3.5-save-art.py`

**Code:**
```python
# 💾 Save Your Art!
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(8)

# 🎨 Draw a colorful flower
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
for color in colors:
    t.color(color)
    t.circle(50)
    t.right(60)

# 💾 Save your artwork!
screen = turtle.Screen()
screen.getcanvas().postscript(file="my-artwork.eps")
print("✨ Your art is saved as 'my-artwork.eps'!")

# ✨ Keep window open
turtle.done()
```

**Say:** "Now you can save your art and keep it forever!"

**Do:**
- Open the file
- Run it and watch the colorful flower
- Look in the folder - there's a file called "my-artwork.eps"!
- Change the filename to save different art
- Draw your own pattern and save it

**Celebrate:** "You saved your art! You can show it to everyone!"

---

## Tips for Success

- Go slow. One lesson per day is perfect.
- Let them experiment. Mistakes are fun!
- Celebrate everything. Every run is a win.
- If they're excited, let them play longer.
- If they're tired, stop and come back later.

**Have fun!**
