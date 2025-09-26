# guess_number.py

import random

secret_number = random.randint(1, 50)

print("Welcome to the Guess-the-Number Game!")
print("I have chosen a number between 1 and 50. Try to guess it!")

attempts = 0
guess = 0

while guess != secret_number:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"Correct! The number was {secret_number}.")
        print(f"You guessed it in {attempts} attempts.")
