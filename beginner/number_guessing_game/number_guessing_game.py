import random

number_to_guess = random.randint(1,100)

while True:
    try:
        user_guess = int(input("Guess the number between 1 and 100: "))

        if user_guess > number_to_guess:
            print("Too high!")
        elif user_guess < number_to_guess:
            print("Low!")
        else:
            print("Congratulations! You guessed the number.")
            break
    except ValueError:
        print("Please enter a invalid number")
