# Phase 2 Preview: Turtle Platformer

**For Parents & Facilitators**

This document previews Phase 2 of the curriculum, explaining what platformer concepts will be introduced and how Phase 1 has prepared the learner for success.

---

## What is Phase 2?

Phase 2 transforms the learner's turtle graphics skills into a complete platformer game. Using the same turtle module they already know, we'll add:

- ⬆️ **Jumping** - Press space to jump up
- ⬇️ **Gravity** - Always pulling down (like real life)
- 🟫 **Platforms** - Solid surfaces to stand on
- 🚧 **Enemies** - Moving obstacles to avoid
- 🎯 **Goals** - Reach the end to complete the level
- 📊 **Levels** - Progress through different challenges

**Key point:** It's still turtle graphics, just with game mechanics!

---

## Phase 2 Lesson Overview

### Lesson 6: Gravity & Jumping (5 individual lessons)

**Goal:** Understand how gravity and jumping work in platformer games

**Individual Lessons:**
1. **Make the Turtle Jump** - Press space to go up
2. **Gravity Pulls Down** - Turtle falls back down
3. **Jump Higher or Lower** - Change jump strength
4. **Falling Speed** - Gravity makes falling faster
5. **Your First Jump Game** - Simple jumping challenge

**What learner will understand:**
- Gravity is a constant downward force
- Jumping sets upward velocity
- Velocity changes position over time
- Falling gets faster (acceleration)

**Phase 1 preparation:**
- Already knows keyboard control (Lesson 4)
- Already knows variables (Lesson 5)
- Already knows movement (Lesson 1)

---

### Lesson 7: Platforms (5 individual lessons)

**Goal:** Create solid surfaces that stop falling

**Individual Lessons:**
1. **Draw a Platform** - Rectangle as ground
2. **Land on Platform** - Stop falling when touching
3. **Multiple Platforms** - Different heights
4. **Jump Between Platforms** - Navigate level
5. **Your First Platform Level** - Complete layout

**What learner will understand:**
- Platforms are rectangles
- Collision detection stops falling
- Can have platforms at different heights
- Level layout creates challenges

**Phase 1 preparation:**
- Already knows collision detection (Lesson 5)
- Already knows drawing shapes (Lesson 2)
- Already knows positioning (Lesson 1)

---

### Lesson 8: Enemies & Obstacles (5 individual lessons)

**Goal:** Add moving challenges to avoid

**Individual Lessons:**
1. **Create a Moving Enemy** - Back and forth movement
2. **Detect Enemy Collision** - Game over when hit
3. **Multiple Enemies** - More challenges
4. **Different Movement Patterns** - Circular, vertical
5. **Your First Challenge Level** - Avoid enemies to win

**What learner will understand:**
- Enemies move in patterns
- Collision with enemies ends game
- Timing and skill matter
- Different patterns create variety

**Phase 1 preparation:**
- Already knows moving objects (Lesson 5.5)
- Already knows collision detection (Lesson 5.2)
- Already knows game over state (Lesson 5.6)

---

### Lesson 9: Level Progression (5 individual lessons)

**Goal:** Create multiple levels with increasing difficulty

**Individual Lessons:**
1. **Create Level Data** - Store platform positions
2. **Load a Level** - Build level from data
3. **Goal Object** - Reach to complete level
4. **Next Level** - Load next level on completion
5. **Your First Multi-Level Game** - 3 levels to complete

**What learner will understand:**
- Levels are data (positions, sizes)
- Loading data creates level
- Reaching goal advances to next level
- Difficulty can increase

**Phase 1 preparation:**
- Already knows lists (Lesson 3, 5)
- Already knows multiple objects (Lesson 5.4)
- Already knows game states (Lesson 5.6)

---

### Lesson 10: Polish & Features (5 individual lessons)

**Goal:** Add features that make games feel complete

**Individual Lessons:**
1. **Lives System** - Multiple chances
2. **Power-Ups** - Temporary abilities (double jump, speed)
3. **Timer Challenge** - Complete level before time runs out
4. **High Score** - Track best performance
5. **Your Complete Platformer** - Full game with all features!

**What learner will understand:**
- Games have multiple systems working together
- Features add depth and replayability
- Polish makes games feel professional
- They can create complete games!

**Phase 1 preparation:**
- Already knows score tracking (Lesson 5.3)
- Already knows reset functionality (Lesson 5.7)
- Already knows game states (Lesson 5.6)

---

## Key Platformer Concepts

### 1. Gravity

**What it is:** A constant force pulling objects down

**How it works:**
```python
velocity_y = 0  # Start not moving vertically
gravity = 1     # How strong gravity pulls

# Every frame:
velocity_y += gravity      # Gravity increases falling speed
player.y -= velocity_y     # Move down by velocity
```

**Visual explanation:**
```
Frame 1: velocity_y = 0  →  Not moving
Frame 2: velocity_y = 1  →  Falling slowly
Frame 3: velocity_y = 2  →  Falling faster
Frame 4: velocity_y = 3  →  Falling even faster
Frame 5: velocity_y = 4  →  Falling very fast!
```

**Real-world connection:** "Just like when you drop a ball - it falls faster and faster!"

**Phase 1 connection:** Similar to Lesson 5.5 moving obstacle, but always downward

---

### 2. Jumping

**What it is:** Setting upward velocity to counteract gravity

**How it works:**
```python
def jump():
    if on_platform:  # Can only jump when on ground
        velocity_y = -15  # Negative = upward
```

**Visual explanation:**
```
Press Space:  velocity_y = -15  →  Going up fast!
Frame 1:      velocity_y = -14  →  Still going up
Frame 2:      velocity_y = -13  →  Still going up
Frame 3:      velocity_y = -12  →  Slowing down
...
Frame 15:     velocity_y = 0    →  Peak of jump
Frame 16:     velocity_y = 1    →  Starting to fall
Frame 17:     velocity_y = 2    →  Falling faster
```

**Real-world connection:** "Like jumping in real life - you go up, slow down, then fall back down!"

**Phase 1 connection:** Similar to keyboard control (Lesson 4), but with physics

---

### 3. Platform Collision

**What it is:** Detecting when player touches a platform and stopping the fall

**How it works:**
```python
# Check if player is falling onto platform
if velocity_y > 0:  # Falling down
    if player_bottom >= platform_top:  # Touching platform
        player.y = platform_top  # Place on platform
        velocity_y = 0           # Stop falling
        on_platform = True       # Can jump again
```

**Visual explanation:**
```
Before collision:
┌────────┐
│ Player │  ← Falling (velocity_y = 5)
└────────┘
    ↓
    ↓
─────────────  ← Platform
    
After collision:
┌────────┐
│ Player │  ← On platform (velocity_y = 0)
└────────┘
─────────────  ← Platform (touching)
```

**Real-world connection:** "Like standing on the floor - it stops you from falling through!"

**Phase 1 connection:** Similar to coin collision (Lesson 5.2), but stops movement instead of collecting

---

### 4. Enemy Patterns

**What it is:** Predictable movement that creates challenges

**Common patterns:**

**Horizontal (back and forth):**
```python
enemy.x += speed * direction
if enemy.x > right_edge or enemy.x < left_edge:
    direction *= -1  # Turn around
```

**Vertical (up and down):**
```python
enemy.y += speed * direction
if enemy.y > bottom or enemy.y < top:
    direction *= -1  # Turn around
```

**Circular:**
```python
angle += speed
enemy.x = center_x + radius * cos(angle)
enemy.y = center_y + radius * sin(angle)
```

**Visual explanation:**
```
Horizontal:
🚧 ──→ ──→ ──→ [edge] ←── ←── ←── 🚧

Vertical:
      🚧
      ↓
      ↓
      ↓
      ↑
      ↑
      🚧

Circular:
      🚧
    ↙   ↘
  ←       →
    ↖   ↗
      🚧
```

**Real-world connection:** "Like enemies in your favorite platform games!"

**Phase 1 connection:** Exactly like Lesson 5.5 moving obstacle, just with different patterns

---

### 5. Level Data

**What it is:** Storing level layout as data instead of code

**How it works:**
```python
level_1 = {
    "platforms": [
        {"x": 0, "y": 0, "width": 800, "height": 20},      # Ground
        {"x": 200, "y": 100, "width": 150, "height": 20},  # Platform 1
        {"x": 400, "y": 200, "width": 150, "height": 20},  # Platform 2
    ],
    "enemies": [
        {"x": 300, "y": 50, "pattern": "horizontal"},
    ],
    "goal": {"x": 700, "y": 250}
}
```

**Visual explanation:**
```
Level 1 Layout:
                                    🎯 Goal
                        ─────────────
            ─────────────
─────────────────────────────────────────
         🚧
```

**Why it's useful:**
- Easy to create new levels
- Can load levels from files
- Separate data from code
- Easy to modify and test

**Phase 1 connection:** Similar to Lesson 5.4 multiple coins using lists

---

## How Phase 1 Prepared the Learner

### Concept Readiness Table

| Phase 2 Concept | Phase 1 Foundation | Ready? |
|-----------------|-------------------|--------|
| Gravity (velocity_y) | Variables (score) | ✅ Yes |
| Jumping (keyboard) | Arrow key control | ✅ Yes |
| Platform collision | Coin collision | ✅ Yes |
| Enemy movement | Moving obstacle | ✅ Yes |
| Game states | Playing/Game Over | ✅ Yes |
| Level data | Lists of coins | ✅ Yes |
| Multiple objects | Multiple coins | ✅ Yes |
| Reset/Restart | Reset game | ✅ Yes |

**Conclusion:** The learner is fully prepared for Phase 2!

---

## Visual Diagrams

### Diagram 1: Gravity Concept

```
🐢 Turtle at rest
│
│  Press Space to Jump
│
▼
🐢 ↑ velocity_y = -15 (going up fast)
│
│  Gravity pulls down
│
▼
🐢 ↑ velocity_y = -10 (still going up, slower)
│
│  Gravity pulls down
│
▼
🐢 ↑ velocity_y = -5 (still going up, very slow)
│
│  Gravity pulls down
│
▼
🐢 ─ velocity_y = 0 (peak of jump)
│
│  Gravity pulls down
│
▼
🐢 ↓ velocity_y = 5 (falling)
│
│  Gravity pulls down
│
▼
🐢 ↓ velocity_y = 10 (falling faster)
│
│  Gravity pulls down
│
▼
🐢 ↓ velocity_y = 15 (falling very fast)
│
│  Hit platform!
│
▼
🐢 ─ velocity_y = 0 (on platform)
─────────────────────────
```

---

### Diagram 2: Platform Collision

```
BEFORE COLLISION:
┌────────┐
│   🐢   │  ← Player (y = 150, velocity_y = 5)
└────────┘
    ↓
    ↓  Falling
    ↓
─────────────  ← Platform (y = 100)


COLLISION DETECTED:
┌────────┐
│   🐢   │  ← Player bottom (y = 145) >= Platform top (y = 100)
└────────┘
─────────────  ← Platform


AFTER COLLISION:
┌────────┐
│   🐢   │  ← Player placed on platform (y = 100, velocity_y = 0)
└────────┘
─────────────  ← Platform (touching)
```

---

### Diagram 3: Enemy Movement Pattern

```
HORIZONTAL PATTERN:

Start:  🚧 ──→ speed = 3, direction = 1
        x = 100

Frame 1: 🚧 ──→ x = 103
Frame 2:  🚧 ──→ x = 106
Frame 3:   🚧 ──→ x = 109
...
Frame N:           🚧 ──→ x = 297 (near edge at 300)
Frame N+1:         🚧 ←── x = 300, direction = -1 (turn around!)
Frame N+2:        🚧 ←── x = 297
Frame N+3:       🚧 ←── x = 294
...
Back to start: 🚧 ──→ x = 100, direction = 1 (turn around!)
```

---

### Diagram 4: Complete Platformer Level

```
                                        🎯 Goal
                            ─────────────────
                                  🚧 Enemy
                ─────────────────
    🚧 Enemy
─────────────────────────────────────────────────────
🐢 Player

Controls:
← → : Move left/right
Space: Jump
Goal: Reach the 🎯 without hitting 🚧 enemies!
```

---

## Teaching Approach for Phase 2

### Same Visual-First Philosophy

Phase 2 maintains the same teaching approach as Phase 1:

✅ **Visual feedback first** - See gravity, see jumping, see collision
✅ **Minimal text** - Short comments, simple explanations
✅ **Tiny steps** - One concept per lesson
✅ **Immediate results** - Code runs right away
✅ **Experimentation** - Change values, see what happens
✅ **Celebration** - Every success is exciting!

### New: Physics Intuition

Phase 2 adds physics concepts, but keeps them intuitive:

- **Gravity:** "It pulls down, like real life"
- **Velocity:** "How fast you're moving"
- **Acceleration:** "Getting faster"
- **Collision:** "Touching something solid"

**No complex math** - Just simple addition and comparison

### New: Game Design Thinking

Phase 2 introduces game design concepts:

- **Challenge:** "How do we make it fun but not too hard?"
- **Progression:** "Each level should be a bit harder"
- **Feedback:** "Player should know what's happening"
- **Polish:** "Small details make games feel good"

**Framed as creativity** - "What kind of level do you want to make?"

---

## Transition Timeline

### Recommended Schedule

**Week 1: Transition**
- Day 1: Run transition-to-phase2.py together
- Day 2: Talk about favorite platformer games
- Day 3: Review Phase 1 favorite lessons
- Day 4: Read this preview together
- Day 5: Get excited, prepare to start!

**Week 2-3: Lesson 6 (Gravity & Jumping)**
- 5 individual lessons, one per day
- Take weekends off
- Celebrate completing jumping mechanics!

**Week 4-5: Lesson 7 (Platforms)**
- 5 individual lessons, one per day
- Take weekends off
- Celebrate creating first platform level!

**Week 6-7: Lesson 8 (Enemies & Obstacles)**
- 5 individual lessons, one per day
- Take weekends off
- Celebrate adding challenges!

**Week 8-9: Lesson 9 (Level Progression)**
- 5 individual lessons, one per day
- Take weekends off
- Celebrate multi-level game!

**Week 10-11: Lesson 10 (Polish & Features)**
- 5 individual lessons, one per day
- Take weekends off
- Celebrate complete platformer!

**Total time:** About 3 months at a comfortable pace

---

## Success Indicators

### Ready to Start Phase 2
- ✅ Completed all Phase 1 lessons
- ✅ Can explain what their code does
- ✅ Experiments with changing values
- ✅ Excited about making games
- ✅ Comfortable with VS Code and Python

### Progressing Well in Phase 2
- ✅ Understands gravity concept
- ✅ Can implement jumping
- ✅ Creates platform layouts
- ✅ Adds enemies successfully
- ✅ Shows excitement and engagement

### Ready for Phase 3
- ✅ Created complete platformer
- ✅ Understands all game mechanics
- ✅ Can design own levels
- ✅ Wants to make games look more professional
- ✅ Ready for new tools (pygame)

---

## Common Questions

### "Will Phase 2 be harder than Phase 1?"

**Answer:** Phase 2 introduces new concepts, but the learner is ready! We'll go just as slow, with the same tiny steps. The concepts build directly on what they already know.

**Key point:** It's not harder, it's more sophisticated. There's a difference!

---

### "How long will Phase 2 take?"

**Answer:** About 3 months at one lesson per day, with weekends off. But every learner is different - go at their pace!

**Key point:** Mastery matters more than speed.

---

### "What if they struggle with physics concepts?"

**Answer:** Keep it visual and intuitive. Don't explain the math - show the behavior. "Gravity pulls down" is enough. They'll understand through experimentation.

**Key point:** Intuition first, theory later (much later, maybe never).

---

### "Can they skip Phase 2 and go straight to Phase 3?"

**Answer:** Not recommended. Phase 2 teaches game mechanics using familiar tools (turtle). Phase 3 introduces new tools (pygame) AND new concepts. That's too much at once.

**Key point:** Phase 2 is the bridge that makes Phase 3 possible.

---

### "What if they want to stay in Phase 1 longer?"

**Answer:** That's fine! Let them create more art, more games, more experiments. Phase 1 has infinite creative possibilities.

**Key point:** Follow their interest and readiness.

---

### "Will they still use turtle in Phase 2?"

**Answer:** Yes! Phase 2 uses the same turtle module they already know. We're just adding game mechanics on top of it.

**Key point:** Familiar tools reduce cognitive load for new concepts.

---

## Materials Needed for Phase 2

### Software (Same as Phase 1)
- ✅ Python 3.11+
- ✅ VS Code
- ✅ Python extension for VS Code

**No new installations needed!**

### Phase 2 Lesson Files
- 25 individual lesson files (lesson6.1 through lesson10.5)
- 5 guide documents (lesson6-guide.md through lesson10-guide.md)
- Screenshots and diagrams
- Example games

**All will be provided in the curriculum!**

### Optional Enhancements
- 🎮 Game controller (if learner prefers over keyboard)
- 🖥️ Larger monitor (easier to see game)
- 🔊 Speakers (for celebration sounds)

**Not required, just nice to have!**

---

## Encouragement for Facilitators

You've successfully guided the learner through Phase 1 - that's amazing! You've helped them:

- Learn programming fundamentals
- Build confidence with code
- Create art and games
- Develop problem-solving skills
- Have fun with programming!

Phase 2 will build on this success. The approach stays the same:
- Visual-first
- Minimal text
- Tiny steps
- Lots of celebration
- Follow their interest

**You've got this!** And more importantly, **they've got this!**

The learner is ready. You're ready. Let's make some platformer games! 🎮✨

---

## Next Steps

1. ✅ Read this preview document
2. ✅ Run transition-to-phase2.py with learner
3. ✅ Discuss favorite platformer games
4. ✅ Get excited together!
5. ✅ When ready, start Phase 2 Lesson 6.1: "Make the Turtle Jump!"

**The adventure continues!** 🚀

