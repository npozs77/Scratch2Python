# Visual Python Learning Curriculum

A visual, minimal-text Python learning path designed for autistic learners transitioning from Scratch to Python/VS Code. This curriculum uses turtle graphics to provide immediate visual feedback and pattern-based learning.

## 🎯 Overview

This curriculum is specifically designed for learners who:
- Have experience with Scratch visual programming
- Benefit from visual feedback and minimal text
- Learn best through pattern recognition and hands-on experimentation
- Are interested in game development and interactive programs

## 📚 Curriculum Structure

### Phase 1: Turtle Graphics Basics (Current)

**Lesson 1: Numbers and Colors** (5 lessons)
- Move forward, change distance, turn angles, change colors, predict outcomes

**Lesson 2: Patterns and Repetition** (4 lessons)
- Draw shapes using loops, understand repetition patterns

**Lesson 3: Creative Expression** (5 lessons)
- Random colors, spirals, stars, speed control, save artwork

**Lesson 4: Interactive Control** (5 lessons)
- Keyboard input, arrow key movement, drawing while moving

**Lesson 5: Game Elements** (7 lessons)
- Collectibles, collision detection, scoring, obstacles, game states

### Future Phases

- **Phase 2**: Turtle mini-platformer with gravity and platforms
- **Phase 3**: Pygame transition with sprites and sounds
- **Phase 4**: Advanced game development with level editors

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher installed
- VS Code with Python extension
- Basic familiarity with running Python files

### Quick Start

1. Navigate to `lessons/Phase1/lesson1/`
2. Open `lesson1.1-move-forward.py`
3. Run the file and watch the turtle move!
4. Follow the guide in `lesson1-guide.md`

### For Parents & Facilitators

Start with the comprehensive guides in the `docs/` folder:
- `master-guide.md` - Complete curriculum overview
- `concept-map.md` - How concepts progress across phases
- `troubleshooting.md` - Common issues and solutions

## 📁 Project Structure

```
.
├── lessons/
│   └── Phase1/
│       ├── lesson1/          # Numbers and Colors
│       ├── lesson2/          # Patterns and Repetition
│       ├── lesson3/          # Creative Expression
│       ├── lesson4/          # Interactive Control
│       └── lesson5/          # Game Elements
├── docs/
│   ├── master-guide.md       # Complete teaching guide
│   ├── concept-map.md        # Concept progression
│   ├── troubleshooting.md    # Common issues
│   └── progress-chart.md     # Visual progress tracking
├── assets/
│   ├── diagrams/             # Visual explanations
│   └── scratch-blocks/       # Scratch-to-Python bridges
└── .kiro/specs/              # Design documentation
```

## 🎓 Teaching Approach

### Key Principles

1. **Visual First**: Every concept shows immediate visual feedback
2. **Minimal Text**: One sentence instructions, emoji comments
3. **Pattern-Based**: Consistent structure across all lessons
4. **Experimentation**: Encourage trying changes safely
5. **Interest-Driven**: Connect to learner's interests (games, art)

### Session Structure

Each lesson follows the same pattern:
1. Run the code first
2. Observe what happens
3. Change one thing
4. Run again and compare
5. Experiment with variations

### Duration

- Each individual lesson: 5-10 minutes
- One lesson per day is ideal
- Move at learner's pace

## 🛠️ Technical Details

### Code Standards

All lesson files follow consistent patterns:
- Emoji comments for visual cues (🐢 🏃 🔄 🎨 ✨)
- Complete, runnable code (no hidden dependencies)
- Maximum 20 lines for early lessons
- No complex syntax (list comprehensions, lambdas, etc.)
- Always ends with `turtle.done()`

### Example Lesson File

```python
# 🐢 My First Turtle Program
import turtle

# 🐢 Create a turtle
t = turtle.Turtle()
t.shape("turtle")

# 🏃 Move forward
t.forward(100)

# ✨ Keep window open
turtle.done()
```

## 📖 Documentation

### For Learners
- Each lesson folder has a README with overview
- Code files have emoji comments
- Visual diagrams show expected output

### For Facilitators
- Each lesson group has a guide document
- Master guide provides complete overview
- Troubleshooting guide covers common issues

### For Developers
- Full spec in `.kiro/specs/visual-python-learning-curriculum/`
- Requirements, design, and tasks documented
- Concept mapping across all phases

## 🎯 Learning Objectives

By completing Phase 1, learners will:
- Understand cause-and-effect in code
- Use loops for repetition
- Control programs with keyboard input
- Detect collisions and track scores
- Create interactive game-like programs
- Build confidence for Phase 2 (platformer games)

## 🤝 Contributing

This curriculum is designed for a specific learner profile. If you're adapting it:
- Maintain visual-first approach
- Keep text minimal
- Test with actual learners
- Document what works and what doesn't

## 📝 License

This curriculum is provided as educational material. Feel free to use and adapt for similar learning contexts.

## 🙏 Acknowledgments

Designed with input from:
- Autistic learners and their families
- Special education professionals
- Game-based learning research
- Scratch visual programming principles

## 📞 Support

For questions about using this curriculum:
- Check `docs/troubleshooting.md` first
- Review the master guide for teaching tips
- Adapt lessons to your learner's pace and interests

---

**Remember**: Every learner is unique. Use this curriculum as a flexible framework, not a rigid script. Celebrate small wins, encourage experimentation, and keep sessions short and positive! 🎉
