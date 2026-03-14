# Number Guessing Game 🎯

## Description

A simple Python command-line game where the computer generates a random number between **1 and 100**, and the user tries to guess it.

## How It Works

1. The program generates a random number between **1 and 100**.
2. The user enters a guess.
3. The program responds with:

   * **"Too high!"** if the guess is greater than the number.
   * **"Too low!"** if the guess is smaller than the number.
4. The game continues until the correct number is guessed.
5. If an invalid input is entered, the program asks the user to enter a valid number.

## Example

```
Guess the number between 1 and 100: 70
Too high!

Guess the number between 1 and 100: 40
Too low!

Guess the number between 1 and 100: 55
Congratulations! You guessed the number.
```

## Requirements

* Python 3
* Uses the built-in `random` module

## What You Practice

* Generating random numbers with `random.randint()`
* Handling user input
* Using loops (`while`)
* Conditional statements (`if / elif / else`)
* Basic error handling with `try` and `except`
