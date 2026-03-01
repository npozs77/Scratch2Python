# Lesson 2: Patterns and Repetition Guide

**For Parents & Facilitators**

This guide has 4 short lessons. Each lesson is 5-10 minutes.

---

## Lesson 2.1: Draw Square

**File:** `lesson2.1-square.py`

**Code:**
```python
# 🟦 Draw a Square
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 🔁 Repeat 4 times to make a square
for i in range(4):
    # 🏃 Move forward
    t.forward(100)
    # 🔄 Turn right
    t.right(90)

# ✨ Keep window open
turtle.done()
```

   ![square](square.png)

**Say:** "Let's make the turtle repeat! This draws a square."

**Do:**
- Open the file
- Run the program and watch it draw all 4 sides
- Point to `range(4)` and say "repeat 4 times"
- Change the 4 to 3 and run again (makes a triangle!)
- Change it back to 4

**Celebrate:** "The turtle repeated! You made a square!"

---

## Lesson 2.2: Draw Triangle

**File:** `lesson2.2-triangle.py`

**Code:**
```python
# 🔺 Draw a Triangle
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 🔁 Repeat 3 times to make a triangle
for i in range(3):
    # 🏃 Move forward
    t.forward(100)
    # 🔄 Turn right
    t.right(120)

# ✨ Keep window open
turtle.done()
```
   ![triangle](triangle.png)

**Say:** "Squares use repeat 4, triangles use repeat 3!"

**Do:**
- Open the file
- Run the program and watch it draw all 3 sides
- Point to `range(3)` and say "repeat 3 times"
- Point to `right(120)` and say "bigger turn for triangle"
- Let them watch the drawing process

**Celebrate:** "You made a triangle! Different shape, different number!"

---

## Lesson 2.3: Draw Polygon

**File:** `lesson2.3-polygon.py`

**Code:**
```python
# 🔷 Draw Different Shapes
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 🔢 Change this number to draw different shapes!
# Try 3 (triangle), 4 (square), 5 (pentagon), 6 (hexagon)
sides = 5

# 🔁 Repeat to make the shape
for i in range(sides):
    # 🏃 Move forward
    t.forward(100)
    # 🔄 Turn right
    t.right(360 / sides)

# ✨ Keep window open
turtle.done()
```
  ![polygon](polygon.png)


  ![shapes](shapes.png)


**Say:** "Change the number to draw different shapes!"

**Do:**
- Open the file and run it (draws a pentagon)
- Point to `sides = 5` and say "5 sides makes a pentagon"
- Change 5 to 3 and run again (triangle!)
- Change to 6 and run again (hexagon!)
- Let them try different numbers (7, 8, 10)

**Celebrate:** "You discovered how to make any shape! Change the number, change the shape!"

---

## Lesson 2.4: Pattern Review

**File:** `lesson2.4-patterns.py`

**Code:**
```python
# 🎨 Pattern Review - Combine Shapes!
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(0)  # Fast drawing

# 🔁 Draw 4 squares in a circle pattern
for i in range(4):
    # 🟦 Draw a square
    for side in range(4):
        t.forward(100)
        t.right(90)
    # 🔄 Turn to next position
    t.right(90)

# ✨ Keep window open
turtle.done()
```
  ![patterns](patterns.png)

**Say:** "Let's combine everything you learned! Watch this pattern!"

**Do:**
- Open the file and run it
- Watch as it draws 4 squares in a circle
- Point to the outer loop: "repeat 4 times"
- Point to the inner loop: "each time, draw a square"
- Try changing the outer 4 to 6 (makes 6 squares!)
- Try changing the inner 4 to 3 (makes triangles instead!)

**Celebrate:** "Amazing! You made a beautiful pattern! You're a pattern master! 🎉"

---

## Tips for Success

- Emphasize "repeat 4 times" not "loop"
- Let them watch the turtle draw each side
- Show how changing the number changes the shape
- Connect to Scratch's "repeat" block if they remember it

**Have fun!**
