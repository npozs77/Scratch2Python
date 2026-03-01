# Troubleshooting Guide

## Overview

This guide helps you handle common issues that arise during learning sessions. Issues are organized by category: Technical Problems, Learner Challenges, and Guide Mistakes.

---

## Technical Problems

### Problem 1: Python Not Installed

**Symptoms**:
- Cannot open .py files
- Double-clicking .py file does nothing
- Error message: "Python not found"

**Solution**:
1. Go to [python.org](https://python.org)
2. Download Python 3.11 or newer
3. During installation, check "Add Python to PATH"
4. Restart computer
5. Test by opening Command Prompt/Terminal and typing: `python --version`

**Prevention**: Complete setup checklist before first lesson

---

### Problem 2: VS Code Not Configured

**Symptoms**:
- No syntax highlighting (all text is same color)
- Cannot run code from VS Code
- No autocomplete suggestions

**Solution**:
1. Open VS Code
2. Click Extensions icon (left sidebar)
3. Search for "Python"
4. Install "Python" extension by Microsoft
5. Restart VS Code
6. Open a .py file - should now have colors

**Prevention**: Complete setup checklist before first lesson

---

### Problem 3: Code Doesn't Run

**Symptoms**:
- Press Run button, nothing happens
- Error message appears
- Turtle window doesn't open

**Solution**:
1. Check for typos - compare to original file
2. Make sure all parentheses match: `(` has `)`
3. Check indentation - spaces should line up
4. Try copying original code again
5. Restart VS Code

**Common Errors**:
- `NameError: name 'turtle' is not defined` → Missing `import turtle` at top
- `SyntaxError: invalid syntax` → Typo or missing parenthesis
- `IndentationError` → Spaces don't line up correctly

**Prevention**: Use copy-paste for initial code, make only suggested changes

---

### Problem 4: Turtle Window Closes Immediately

**Symptoms**:
- Window flashes and disappears
- Can't see the drawing

**Solution**:
1. Make sure code ends with `turtle.done()`
2. If using IDLE, use `turtle.mainloop()` instead
3. Don't close window manually - let code finish

**Prevention**: All lesson files include `turtle.done()` at end

---

### Problem 5: File Not Found

**Symptoms**:
- VS Code shows "Cannot find file"
- Error: "No such file or directory"

**Solution**:
1. Check you're in the correct folder
2. Look at folder path in VS Code
3. Navigate to: `lessons/Phase1/lesson[N]/`
4. Open the correct lesson file

**Prevention**: Keep all lesson files in their lesson folders

---

## Learner Challenges

### Challenge 1: Learner Shows Frustration

**Signs**:
- Pushing away from computer
- Verbal expressions of frustration
- Body language (crossed arms, frowning)
- Refusing to try

**Response**:
1. **Stop immediately** - don't push forward
2. **Return to previous success** - "Let's run the one that worked!"
3. **Take a break** - step away for 5 minutes
4. **End positively** - "You did great! We'll try more next time."
5. **Don't force** - learning happens when ready

**Prevention**:
- Keep sessions under 20 minutes
- Celebrate every small success
- Watch for early signs of fatigue
- End on a high note

---

### Challenge 2: Learner Loses Focus

**Signs**:
- Looking away from screen
- Not responding to questions
- Fidgeting or moving around
- Talking about unrelated topics

**Response**:
1. **Check session length** - might be too long
2. **Run the code** - visual feedback recaptures attention
3. **Connect to interests** - "Let's make it go faster like a race car!"
4. **Take a movement break** - stand up, stretch
5. **End session** - might be done for today

**Prevention**:
- Keep sessions short (10-15 minutes for early lessons)
- Use visual rewards (colors, patterns)
- Connect to learner's interests
- Schedule sessions when learner is alert

---

### Challenge 3: Learner Afraid to Make Changes

**Signs**:
- Hesitates when asked to change code
- Asks "Is this right?" repeatedly
- Won't try without explicit permission
- Worried about "breaking" something

**Response**:
1. **Reassure** - "You can't break it! We can always undo."
2. **Model first** - You make a change, show it's safe
3. **Start tiny** - "Just change this one number"
4. **Celebrate attempts** - "You tried! That's what matters!"
5. **Show undo** - Demonstrate Ctrl+Z to restore

**Prevention**:
- Frame changes as experiments, not tests
- Never use words like "wrong" or "mistake"
- Celebrate unexpected results as discoveries
- Keep backup copies of working code

---

### Challenge 4: Learner Wants to Skip Ahead

**Signs**:
- "Can we do the game now?"
- Rushing through current lesson
- Not engaging with current activity
- Asking about later stages

**Response**:
1. **Acknowledge excitement** - "I know! Games are so cool!"
2. **Show connection** - "This step helps you make that game"
3. **Preview briefly** - Show screenshot of later lesson
4. **Return to current** - "Let's finish this first"
5. **Consider pacing** - Maybe ready to move faster

**Prevention**:
- Connect each lesson to game-making goal
- Show progress chart - "You're getting closer!"
- Keep lessons engaging with visual rewards
- Move at learner's pace (might be faster than expected)

---

### Challenge 5: Learner Makes Unexpected Changes

**Signs**:
- Changes different lines than suggested
- Tries extreme values (9999999)
- Deletes code sections
- Adds random text

**Response**:
1. **Don't panic** - This is exploration!
2. **Run it** - "Let's see what happens!"
3. **Observe together** - "Whoa! Look at that!"
4. **Frame as discovery** - "You found something new!"
5. **Guide back gently** - "Now let's try the original change"

**Prevention**:
- This is actually GOOD - shows engagement!
- Have backup copy of original code
- Encourage experimentation in designated "challenge" sections
- Frame unexpected results positively

---

## Guide Mistakes

### Mistake 1: Explaining Too Much

**Signs**:
- Talking for more than 30 seconds
- Using words like "function", "parameter", "loop"
- Learner's eyes glaze over
- Learner stops engaging

**Fix**:
1. **Stop talking**
2. **Run the code** - show, don't tell
3. **Point** - use finger to indicate what to change
4. **Use simple words** - "repeat" not "loop", "number" not "parameter"
5. **Let code teach** - visual feedback is the teacher

**Prevention**:
- Follow guide's "Say" instructions exactly
- Keep explanations to one short sentence
- Trust the visual feedback
- Remember: show, don't tell

---

### Mistake 2: Moving Too Fast

**Signs**:
- Learner needs repeated prompting
- Learner can't complete independently
- Learner shows confusion
- Learner asks to repeat

**Fix**:
1. **Slow down immediately**
2. **Return to previous lesson**
3. **Repeat current lesson** in next session
4. **Watch for mastery** - can they do it alone?
5. **Adjust expectations** - progress is not linear

**Prevention**:
- Watch for success indicators in guide
- Don't rush to "finish" curriculum
- Mastery matters more than speed
- Repeat lessons until confident

---

### Mistake 3: Doing It For Them

**Signs**:
- You're typing while learner watches
- You're pointing to exact keys to press
- Learner is passive observer
- Learner can't repeat independently

**Fix**:
1. **Step back** - hands off keyboard
2. **Guide verbally** - "Find the line with forward"
3. **Point to screen** - not to keyboard
4. **Wait** - give time to figure it out
5. **Hint gradually** - start vague, get specific only if needed

**Prevention**:
- Learner's hands on keyboard, not yours
- Ask "Where do you think we should change?"
- Celebrate when they find it themselves
- Patience - wait time is learning time

---

### Mistake 4: Skipping Experimentation

**Signs**:
- Rushing through lesson to "finish"
- Not allowing time for free exploration
- Moving to next lesson immediately
- Learner doesn't show excitement

**Fix**:
1. **Slow down**
2. **Invite play** - "What else could we try?"
3. **Give time** - 5 minutes of free exploration
4. **Celebrate discoveries** - "You made that!"
5. **Save creations** - screenshot their work

**Prevention**:
- Experimentation is required, not optional
- Schedule time for it in every session
- This is where real learning happens
- Joy and curiosity drive engagement

---

### Mistake 5: Negative Language About Errors

**Signs**:
- Saying "That's wrong"
- Showing frustration at errors
- Sighing or negative body language
- Learner becomes hesitant

**Fix**:
1. **Reframe immediately** - "Interesting! Let's see..."
2. **Stay positive** - "Let's try something different"
3. **Normalize errors** - "Everyone's code does this sometimes"
4. **Problem-solve together** - "What could we check?"
5. **Celebrate fixing** - "You figured it out!"

**Prevention**:
- Never use words: wrong, mistake, error, bad
- Use words: interesting, different, let's try, discovery
- Model positive problem-solving
- Errors are learning opportunities

---

## Session Management

### When to End a Session

**End immediately if**:
- Learner shows frustration
- Learner loses focus repeatedly
- 20 minutes have passed
- Learner asks to stop

**End on high note if**:
- Learner just succeeded at something
- Learner is excited about result
- Good stopping point reached
- Learner wants to show someone their work

**Don't end if**:
- Learner is deeply engaged
- Learner is experimenting enthusiastically
- Learner asks "Can we do more?"
- Under 10 minutes and going well

### When to Repeat a Lesson

**Repeat if**:
- Learner needed lots of help
- Learner couldn't complete independently
- Learner showed confusion
- Learner asks to do it again

**Don't repeat if**:
- Learner completed successfully
- Learner showed confidence
- Learner asks "What's next?"
- Learner is experimenting beyond lesson

### When to Move Forward

**Move forward if**:
- Learner completed independently
- Learner showed understanding
- Learner experimented successfully
- Learner is excited for more

**Don't move forward if**:
- Any doubt about mastery
- Learner needed significant help
- Learner showed frustration
- Learner wants to repeat

---

## Emergency Contacts

### Technical Support

If you encounter technical issues beyond this guide:
- Python installation issues: [python.org/downloads](https://python.org/downloads)
- VS Code issues: [code.visualstudio.com/docs](https://code.visualstudio.com/docs)
- Turtle graphics issues: [docs.python.org/3/library/turtle.html](https://docs.python.org/3/library/turtle.html)

### Educational Support

If you have questions about:
- Pacing and progression
- Adapting for specific needs
- Handling unique challenges
- Curriculum modifications

Consult with:
- Special education teacher
- Occupational therapist
- Educational psychologist
- Autism specialist

---

## Quick Reference

### Session Checklist

Before each session:
- [ ] Computer ready, VS Code open
- [ ] Correct lesson file open
- [ ] Previous lesson's success fresh in mind
- [ ] 10-20 minutes available
- [ ] Quiet, distraction-free environment
- [ ] Positive, patient mindset

During session:
- [ ] Run code first
- [ ] Observe together
- [ ] Guide one small change
- [ ] Run again
- [ ] Celebrate difference
- [ ] Allow experimentation

After session:
- [ ] Save any creations
- [ ] Note what worked well
- [ ] Note any challenges
- [ ] Plan next session
- [ ] End positively

### Red Flags

Stop and reassess if:
- ⚠️ Learner shows frustration repeatedly
- ⚠️ Learner can't complete lesson after 3 attempts
- ⚠️ Learner loses focus in under 10 minutes
- ⚠️ Learner asks to stop
- ⚠️ You're doing more than guiding

### Green Lights

Continue and celebrate if:
- ✅ Learner completes independently
- ✅ Learner experiments enthusiastically
- ✅ Learner shows excitement
- ✅ Learner asks "What's next?"
- ✅ Learner explains what code does

---

## Remember

**The goal is not to finish the curriculum quickly.**

**The goal is to build confidence, curiosity, and joy in creating with code.**

Take your time. Celebrate small wins. Follow the learner's pace. Make it fun.

You've got this! 🎉
