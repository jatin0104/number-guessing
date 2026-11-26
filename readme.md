# Number Guessing Game

A command-line number guessing game built in Python where the player tries to guess a randomly chosen secret number within a limited number of attempts.

---

## 📖 Game Overview

At the start of each round, the computer picks a random secret number between **1** and **10** (inclusive). The player must guess this number. After each guess, the game checks conditions, provides directional feedback, and tracks remaining attempts.

---

## ⚙️ Game Rules & Conditions

1. **Number Range (`1` to `10`)**:
   - The secret number is randomly generated within `[1, 10]`.
   - The player is prompted to enter an integer within this range.

2. **Input Validation**:
   - If the player enters a number less than `1` or greater than `10`, the game warns the player:
     ```text
     "Please enter the number between 1 to 10"
     ```
   - Out-of-bounds guesses are rejected and do not consume an attempt.

3. **Attempt Tracking & Limits**:
   - The player is given a maximum of **5 attempts**.
   - With each valid guess, the attempt counter increments by `1`, and the remaining attempts (`5 - userAttempt`) are displayed.
   - **Loss Condition**: If the player reaches **5 attempts** without guessing correctly:
     ```text
     "You have exceeded the attempts limit"
     ```
     The game ends immediately.

4. **Comparison & Feedback**:
   - **Too High**: If `userInput > computer`, the game prints:
     ```text
     "Your number is greater than computer number"
     ```
   - **Too Low**: If `userInput < computer`, the game prints:
     ```text
     "your number is less than computer number"
     ```
   - **Win Condition**: If `userInput == computer`:
     ```text
     "You won!"
     ```

5. **Replay Prompt**:
   - Upon winning, the player is asked if they want to play again (`y/n`).
   - Entering `y` (case-insensitive) continues the game, while any other key exits.

---

## 🚀 How to Run

```bash
python3 main.py
```
