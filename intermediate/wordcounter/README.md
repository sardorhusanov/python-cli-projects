# WordCountPro 📚

## Description

A Python command-line tool that analyzes books and displays the **most common words** found in the selected text.
The program downloads public domain books from Project Gutenberg and calculates word frequency.

## How It Works

1. The program displays a list of available books with their authors.
2. The user selects a book by entering its number.
3. The user specifies how many **most common words** they want to see.
4. The program downloads the book text from the internet.
5. The text is cleaned and split into words.
6. Word frequencies are calculated and the most common words are displayed.

## Example

```id="w6q3nv"
Welcome to WordCountPro - a CLI tool that analyzes the most common words in books

Choose a book according to their number:

1. Pride and Prejudice - Jane Austen
2. Moby-Dick - Herman Melville
3. Dracula - Bram Stoker

Enter the number of the book you want: 1
How many most common words do you want: 10

10 most common words in Pride and Prejudice:

1. the - 4500 times
2. to - 4200 times
3. of - 3900 times
...
```

## Requirements

* Python 3
* `requests` library

Install the required library:

```bash
pip install requirements.txt
```

## What You Practice

* Working with **HTTP requests** to download data
* Processing and cleaning **text data**
* Using `collections.Counter` for **frequency analysis**
* Handling **user input and exceptions**
* Building a useful **CLI data analysis tool**
