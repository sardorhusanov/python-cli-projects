# CLI Text File Editor 📄

## Description

A simple Python command-line program that allows users to **open, create, and edit text files** directly from the terminal.

## How It Works

1. The user enters a **filename** to open or create.
2. If the file already exists, its contents are displayed.
3. The user can then enter new text line by line.
4. Typing **SAVE** on a new line saves the content and exits the editor.
5. The program writes the entered text to the specified file.

## Example

```id="9r2kdn"
Enter the filename to open or create: notes.txt

Enter your text (type SAVE on a new line to save and exit):
Buy groceries
Finish homework
SAVE

notes.txt saved.
```

## Requirements

* Python 3

## What You Practice

* Working with **files in Python**
* Reading and writing files
* Checking file existence with `os.path.exists()`
* Handling errors using `try` and `except`
* Building a simple **CLI-based file editor**
