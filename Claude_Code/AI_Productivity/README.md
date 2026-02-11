# Lesson: AI-Powered Productivity with Claude Code

## What This Lesson Covers

In this lesson, we used **Claude Code** (an AI-powered CLI tool) to go from an empty directory to a fully documented Python project in minutes. The goal was to demonstrate how AI can accelerate your development workflow — not just writing code, but generating documentation alongside it.

---

## What We Built

A **Cursed Number Guessing Game** — a Python CLI game where the computer picks a random number between 1 and 100, and roasts you with sarcastic insults every time you guess wrong.

### How to Run It

```bash
python main.py
```

### Sample Output

```
I'm thinking of a number 1-100.
You have infinite attempts... unfortunately.

-> Your guess: 50
Too low. Bro really?
-> Your guess: 75
Too high. 404: brain cells not found
-> Your guess: 63

Finally. Took you 3 tries. I'm disappointed.
```

---

## Step-by-Step: What We Did

### Step 1 — Created `main.py`

We asked Claude Code to create a Python script with the following concepts:

| Concept | How It Was Used |
|---|---|
| `random.randint()` | Generate the secret number |
| `random.choice()` | Pick a random insult from a list |
| `while True` loop | Keep the game running until the correct guess |
| `try / except` | Handle non-numeric input gracefully |
| `if / elif / else` | Compare the guess to the secret number |
| `f-strings` | Format dynamic output messages |
| Modulo operator (`%`) | Trigger a hint every 5 attempts |
| `if __name__ == "__main__"` | Standard Python entry point pattern |

### Step 2 — Created `documentation.md`

We then asked Claude Code to read the script and generate a documentation file summarizing its logic. This produced a clean breakdown of:

- The initialization phase
- The game loop and branching logic
- Error handling behavior
- The entry point

### Step 3 — Created `README.md` (This File)

Finally, we asked Claude Code to turn the entire workflow into a shareable lesson — this file.

---

## Key Python Concepts Demonstrated

### 1. Random Number Generation

```python
secret = random.randint(1, 100)
```

`random.randint(a, b)` returns a random integer where `a <= result <= b`.

### 2. Infinite Loop with a Break Condition

```python
while True:
    # ...
    if guess == secret:
        break
```

The game runs forever until the player guesses correctly, at which point `break` exits the loop.

### 3. Error Handling with Try/Except

```python
try:
    guess = int(input("-> Your guess: "))
except ValueError:
    print("That's not even a number. Impressive.")
```

If the player types something that isn't a number, `int()` raises a `ValueError`. The `except` block catches it so the program doesn't crash.

### 4. The Modulo Trick

```python
if attempts % 5 == 0:
    print(f"(hint: it's still not {guess})")
```

The `%` (modulo) operator returns the remainder of division. When `attempts` is divisible by 5, the remainder is 0 — triggering the hint.

### 5. Entry Point Guard

```python
if __name__ == "__main__":
    cursed_guesser()
```

This ensures `cursed_guesser()` only runs when the script is executed directly (`python main.py`), not when it's imported as a module by another file.

---

## The Bigger Lesson: AI as a Productivity Tool

What we demonstrated here isn't just about a guessing game. It's a workflow:

1. **Describe what you want** — Tell the AI what to build in plain language.
2. **Generate the code** — The AI writes a working script.
3. **Generate the docs** — The AI reads its own output and documents it.
4. **Package it as a lesson** — The AI turns the whole process into something shareable.

This loop — **build, document, teach** — is where AI tools like Claude Code shine. You spend less time on boilerplate and more time on learning, iterating, and shipping.

---

## Project Structure

```
AI_Productivity/
  main.py              # The cursed guessing game script
  documentation.md     # Technical summary of main.py logic
  README.md            # This lesson file
```

---

## Try It Yourself

1. Run the game and try to guess the number.
2. Read through `main.py` and modify the insults list — make it your own.
3. Add a feature: limit the player to 10 attempts and end the game if they fail.
4. Ask Claude Code to document your changes automatically.

Happy coding.
