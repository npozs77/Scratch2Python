# 🎮 From Art to Game - Phase 2 Preview!
import turtle
import time

# 🎨 Setup screen
screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("lightblue")
screen.title("Phase 1 Complete! Ready for Phase 2?")

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(3)
t.penup()

# 📝 Create text display
text = turtle.Turtle()
text.hideturtle()
text.penup()
text.goto(0, 250)

# ✨ Phase 1 Review - What you learned!
text.write("Phase 1: What You Learned!", align="center", font=("Arial", 24, "bold"))
time.sleep(2)

# 🏃 Movement
t.goto(-200, 150)
text.goto(0, 150)
text.clear()
text.write("✅ Movement and Colors", align="center", font=("Arial", 18, "normal"))
t.color("blue")
t.forward(100)
time.sleep(1)

# 🔄 Patterns
t.goto(-200, 50)
text.goto(0, 50)
text.clear()
text.write("✅ Patterns with Loops", align="center", font=("Arial", 18, "normal"))
t.color("red")
for i in range(4):
    t.forward(80)
    t.right(90)
time.sleep(1)

# ⌨️ Keyboard control
t.goto(-200, -50)
text.goto(0, -50)
text.clear()
text.write("✅ Keyboard Control", align="center", font=("Arial", 18, "normal"))
t.color("green")
t.goto(-100, -50)
t.goto(0, -50)
t.goto(100, -50)
time.sleep(1)

# 💰 Game elements
t.goto(-200, -150)
text.goto(0, -150)
text.clear()
text.write("✅ Scores and Collisions", align="center", font=("Arial", 18, "normal"))
t.color("gold")
t.goto(0, -150)
t.stamp()
time.sleep(2)

# 🎮 Phase 2 Preview!
screen.clear()
screen.bgcolor("darkblue")

text.goto(0, 200)
text.color("yellow")
text.write("🎮 Phase 2: Platformer Game!", align="center", font=("Arial", 28, "bold"))

# 🐢 Create player
player = turtle.Turtle()
player.shape("turtle")
player.color("blue")
player.penup()
player.goto(-250, -50)

# 🟫 Draw platform
platform = turtle.Turtle()
platform.hideturtle()
platform.penup()
platform.goto(-300, -100)
platform.pendown()
platform.color("brown")
platform.begin_fill()
for i in range(2):
    platform.forward(600)
    platform.right(90)
    platform.forward(20)
    platform.right(90)
platform.end_fill()

# 📝 Show what's coming
info = turtle.Turtle()
info.hideturtle()
info.penup()
info.color("white")

info.goto(0, 100)
info.write("In Phase 2 you'll learn:", align="center", font=("Arial", 18, "bold"))

info.goto(0, 50)
info.write("⬆️ Jumping", align="center", font=("Arial", 16, "normal"))

info.goto(0, 20)
info.write("⬇️ Gravity (falling down)", align="center", font=("Arial", 16, "normal"))

info.goto(0, -10)
info.write("🟫 Standing on platforms", align="center", font=("Arial", 16, "normal"))

info.goto(0, -40)
info.write("🚧 Avoiding moving enemies", align="center", font=("Arial", 16, "normal"))

time.sleep(2)

# 🎯 Show simple jump preview
info.goto(0, -180)
info.write("Watch: A simple jump!", align="center", font=("Arial", 16, "bold"))
time.sleep(1)

# Simple jump animation
velocity_y = 15
for i in range(30):
    player.sety(player.ycor() + velocity_y)
    velocity_y -= 1  # Gravity pulls down
    time.sleep(0.05)
    
    # Land on platform
    if player.ycor() <= -80:
        player.sety(-80)
        break

time.sleep(1)

# 🎉 Celebration
screen.clear()
screen.bgcolor("purple")

celebrate = turtle.Turtle()
celebrate.hideturtle()
celebrate.penup()
celebrate.color("gold")
celebrate.goto(0, 100)
celebrate.write("🎉 You're Ready! 🎉", align="center", font=("Arial", 36, "bold"))

celebrate.goto(0, 0)
celebrate.color("white")
celebrate.write("You learned all the basics!", align="center", font=("Arial", 20, "normal"))

celebrate.goto(0, -50)
celebrate.write("Phase 2 will be fun!", align="center", font=("Arial", 20, "normal"))

celebrate.goto(0, -120)
celebrate.write("Same turtle, new game mechanics!", align="center", font=("Arial", 18, "normal"))

# ✨ Keep window open
turtle.done()
