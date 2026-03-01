# Scratch to Python: Keyboard Control

## Side-by-Side Comparison

```
┌─────────────────────────────────────────────────────────────────────────┐
│                                                                         │
│  SCRATCH 🟦                           PYTHON 🐍                         │
│                                                                         │
│  ┌─────────────────────┐             def move_up():                    │
│  │ when [space ▼] key  │                 t.forward(10)                 │
│  │ pressed             │                                               │
│  │ ┌─────────────────┐ │             screen.onkey(move_up, "space")   │
│  │ │ move 10 steps   │ │             screen.listen()                  │
│  │ └─────────────────┘ │                                               │
│  └─────────────────────┘                                               │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

## 🔗 Connections

- **when [space] key pressed** ➜ **screen.onkey(move_up, "space")** — Listen for key
- **Blocks inside** ➜ **Code in function** — What happens when pressed
- **Different keys** ➜ **"Up", "Down", "Left", "Right"** — Control movement!

## ✨ Key Similarity

Both respond to keyboard! Python is more powerful - you can do anything when a key is pressed!
