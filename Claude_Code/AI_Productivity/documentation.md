# main.py — Cursed Number Guessing Game

## Overview

A command-line number guessing game that roasts the player after every wrong guess.

## Logic Flow

1. **Initialization** — A random secret number between 1 and 100 is generated. An attempt counter starts at 0 and a list of sarcastic insult strings is defined.

2. **Game Loop** — The player is prompted to enter guesses indefinitely until they find the correct number:
   - **Correct guess** — Prints the total number of attempts with a dismissive message and exits the loop.
   - **Too low** — Tells the player the guess is too low, followed by a random insult.
   - **Too high** — Tells the player the guess is too high, followed by a random insult.

3. **Milestone Hint** — Every 5 attempts, a useless "hint" is printed that just confirms their last guess was wrong.

4. **Error Handling** — If the player enters a non-integer value, a `ValueError` is caught and they get mocked for it. The attempt counter is not incremented.

5. **Entry Point** — The `cursed_guesser()` function runs when the script is executed directly via `if __name__ == "__main__"`.

## Dependencies

- `random` (Python standard library)
