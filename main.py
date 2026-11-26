"""Number Guessing Game

A CLI-based game where the player attempts to guess a randomly chosen
number between 1 and 10 within a maximum of 5 attempts.
"""

import random

# Game constants
MIN_RANGE = 1
MAX_RANGE = 10
MAX_ATTEMPTS = 5

print("Welcome to the Number Guessing Game!\n")

# Track the total number of attempts used by the player
userAttempt = 0

# Main game loop
while True:
    # Generate the secret target number (1 to 10)
    computer = random.randint(MIN_RANGE, MAX_RANGE)

    # Prompt user for their guess
    userInput = int(input(f"Enter the number of your choice between {MIN_RANGE} to {MAX_RANGE}: "))

    # Validate that the guess falls within the allowed range
    if userInput < MIN_RANGE or userInput > MAX_RANGE:
        print(f"Please enter the number between {MIN_RANGE} to {MAX_RANGE}")
        continue

    # Record the valid attempt and display remaining tries
    userAttempt += 1
    print(f"Attempts left {MAX_ATTEMPTS - userAttempt}")

    # Enforce attempt limit (game over condition)
    if userAttempt == MAX_ATTEMPTS:
        print("You have exceeded the attempts limit")
        break

    # Display the current round choices
    print(f"You choose {userInput}")
    print(f"Computer choose {computer}")

    # Compare user guess with target number and provide directional feedback
    if userInput > computer:
        print("Your number is greater than computer number")
    elif userInput == computer:
        print("You won!")

        # Handle replay option on victory
        playAgain = input("Wanna play again? (y/n)")
        if playAgain.lower() == "y":
            continue
        else:
            break
    else:
        print("your number is less than computer number")
