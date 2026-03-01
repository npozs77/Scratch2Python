# Scratch to Python: Complete Overview

## 🌉 Bridge from Scratch to Python

You already know Scratch! Python uses the same ideas with different words.

---

## 📋 Quick Reference

| What You Want | Scratch Block | Python Code |
|---------------|---------------|-------------|
| Move forward | `move (10) steps` | `t.forward(100)` |
| Turn right | `turn ↻ (90) degrees` | `t.right(90)` |
| Turn left | `turn ↺ (90) degrees` | `t.left(90)` |
| Change color | `set pen color to [red]` | `t.color("red")` |
| Repeat 4 times | `repeat (4)` | `for i in range(4):` |
| When key pressed | `when [space] key pressed` | `screen.onkey(move, "space")` |

---

## 🎯 Key Similarities

### 1. Same Logic
Both Scratch and Python follow the same thinking:
- Do actions in order (top to bottom)
- Repeat actions (loops)
- Respond to events (keyboard)

### 2. Numbers Control Everything
Change the numbers to change what happens:
- **Scratch:** `move (10) steps` → `move (50) steps`
- **Python:** `t.forward(10)` → `t.forward(50)`

### 3. Indentation = Nesting
What's inside blocks in Scratch is indented in Python:

```
SCRATCH:                    PYTHON:
┌─────────────────┐         for i in range(4):
│ repeat (4)      │             t.forward(100)  ← indented
│ ┌─────────────┐ │             t.right(90)    ← indented
│ │ move 10     │ │
│ │ turn 90     │ │
│ └─────────────┘ │
└─────────────────┘
```

---

## 💪 Python is More Powerful

Python can do everything Scratch can do, plus:
- Work with bigger numbers
- Create more complex patterns
- Make real games
- Build websites and apps
- Control robots

**But it follows the same logic you already know!**

---

## 🚀 You're Ready!

If you can use Scratch, you can use Python. Same ideas, just typed instead of dragged!

