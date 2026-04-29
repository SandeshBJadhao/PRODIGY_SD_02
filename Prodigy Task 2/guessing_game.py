import random

def guessing_game():
    print("Welcome to the Number Guessing Game!")
    print("Guess a number between 1 and 100")

    number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess > number:
            print("Too High! Try again.")
        elif guess < number:
            print("Too Low! Try again.")
        else:
            print(f" Correct! You guessed the number in {attempts} attempts.")
            break

guessing_game()