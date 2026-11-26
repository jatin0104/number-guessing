# Number Guessing Game

A command-line number guessing game built in Python.

---

## 🎯 Milestones

### Milestone 1: Core Game Loop
1. Take a guessing range from the user (e.g., `1` to `100`).
2. Generate a secret random number using Python's `random` module.
3. Validate that the user's input falls within the valid range.
4. Compare user guess with the secret number:
   - Print **"Too low"** if the guess is less than the target number.
   - Print **"Too high"** if the guess is greater than the target number.
5. Repeat until the user correctly guesses the secret number.

### Milestone 2: Attempt Limits & Scoring
1. Track the number of guess attempts made by the user.
2. Limit the player to **5 attempts**:
   - If the user fails to guess within 5 attempts, display **"You lose!"** and reveal the secret number.
3. If the user guesses correctly, display the total number of attempts taken to win.

---

## 🚀 How to Run

```bash
python3 main.py
```
