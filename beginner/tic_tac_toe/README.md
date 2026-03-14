# Tic-Tac-Toe (CLI) ❌⭕

## Description

A command-line implementation of the classic **Tic-Tac-Toe** game written in Python. Two players take turns placing their marks (`X` and `O`) on a 3×3 board until one player wins or the board is full.

This project contains **two implementations**:

* **simple_solution.py** – a straightforward version focusing on basic game logic.
* **clean_solution.py** – a more structured version with better organization, reusable functions, and colored output in the terminal.

## How It Works

1. A **3×3 board** is created using a nested list.
2. Players take turns entering the **row and column position (0–2)** where they want to place their mark.
3. The program checks:

   * If the input is valid.
   * If the selected cell is empty.
4. After each move, the board is printed and the program checks for:

   * A **winning condition** (row, column, or diagonal).
   * A **draw** if the board is full.
5. The game continues until a player wins or the game ends in a draw.

## Example

```id="3b3k8n"
---+---+---
 X |   | O
---+---+---
   | X |  
---+---+---
 O |   | X
---+---+---

Player X wins!
```

## Project Structure

```id="z2y1y9"
tic_tac_toe/
│
├── simple_solution.py
├── clean_solution.py
└── README.md
```

## Requirements

### For the simple solution

* Python 3

### For the clean solution

* Python 3
* `termcolor` library

Install the required library:

```bash
pip install requirements.txt
```

## What You Practice

* Working with **2D lists (game board representation)**
* Implementing **game logic and win conditions**
* Handling **user input and validation**
* Organizing code with **functions**
* Structuring a small **CLI-based game application**
