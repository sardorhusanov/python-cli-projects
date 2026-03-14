# Dice Rolling Simulator 🎲

## Description

This is a simple Python command-line program that simulates rolling two dice.
The user can choose to roll the dice or exit the program.

## How the Project Works

1. The program asks the user: **"Roll the dice? (y/n)"**.
2. If the user enters **y**, the program generates two random numbers between **1 and 6**.
3. The two numbers are printed as the result of the dice roll.
4. The program keeps running and asking the user again.
5. If the user enters **n**, the program stops and prints **"Thanks for playing!"**.
6. If the user enters anything else, the program prints **"Invalid choice!"** and asks again.

## Example Output

```
Roll the dice? (y/n): y
(2, 5)

Roll the dice? (y/n): y
(6, 1)

Roll the dice? (y/n): n
Thanks for playing!
```

## Requirements

* Python 3
* Uses Python's built-in `random` module

## What can Practiced

* `while` loops
* `if / elif / else` conditions
* user input with `input()`
* generating random numbers with `random.randint()`
* simple command-line interaction
