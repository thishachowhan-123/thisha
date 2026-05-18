import random

def guessing_game():

    secret_number = random.randint(1, 12043)

    guess = int(input("Guess number between 1 and 12043 : "))

    if guess == secret_number:
        print("Correct Guess")

    else:
        print("Wrong Guess")
        print("Number was:", secret_number)

guessing_game()