"""Number Guessing Game

A simple CLI game where the player tries to guess a randomly generated
number between 1 and 100 with hints provided after each guess.
"""

import random

print("Welcome to the Number Guessing Game!\n")

# Main game loop
while True:
    # Generate a secret random target number between 1 and 100
    computer = random.randint(1, 100)

    # Prompt the player for their guess
    userInput = int(input("Enter the number of your choice between 1 to 100: "))

    # Validate that the guessed number is within the valid range
    if userInput < 1 or userInput > 100:
        print("Please enter the number between 1 to 100")
        continue

    # Display choices
    print(f"You choose {userInput}")
    print(f"Computer choose {computer}")

    # Evaluate the guess against the secret number and provide feedback
    if userInput > computer:
        print("Your number is greater than computer number")
    elif userInput == computer:
        print("You won!")

        # Ask the player if they wish to start another round
        playAgain = input("Wanna play again? (y/n)")
        if playAgain.lower() == "y":
            continue
        else:
            break
    else:
        print("your number is less than computer number")


