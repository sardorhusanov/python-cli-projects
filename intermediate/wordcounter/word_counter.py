import requests
from collections import Counter

books = {
    "Pride and Prejudice": {
        "author": "Jane Austen",
        "text_link": "https://www.gutenberg.org/cache/epub/1342/pg1342.txt"
    },
    "Moby-Dick": {
        "author": "Herman Melville",
        "text_link": "https://www.gutenberg.org/cache/epub/2701/pg2701.txt"
    },
    "Dracula": {
        "author": "Bram Stoker",
        "text_link": "https://www.gutenberg.org/cache/epub/345/pg345.txt"
    },
    "Frankenstein": {
        "author": "Mary Shelley",
        "text_link": "https://www.gutenberg.org/cache/epub/84/pg84.txt"
    },
    "The Adventures of Sherlock Holmes": {
        "author": "Arthur Conan Doyle",
        "text_link": "https://www.gutenberg.org/cache/epub/1661/pg1661.txt"
    },
    "Alice's Adventures in Wonderland": {
        "author": "Lewis Carroll",
        "text_link": "https://www.gutenberg.org/cache/epub/11/pg11.txt"
    },
    "The Picture of Dorian Gray": {
        "author": "Oscar Wilde",
        "text_link": "https://www.gutenberg.org/cache/epub/174/pg174.txt"
    },
    "War and Peace": {
        "author": "Leo Tolstoy",
        "text_link": "https://www.gutenberg.org/cache/epub/2600/pg2600.txt"
    },
    "Hamlet": {
        "author": "William Shakespeare",
        "text_link": "https://www.gutenberg.org/cache/epub/1524/pg1524.txt"
    }
}

print("\nWelcome to WordCountPro - a CLI tool that analyzes the most common words in books\n")

book_list = list(books.keys())

# Display numbered book list
print("Choose a book by according by their number in the list:\n")
for index, (book, details) in enumerate(books.items(), start=1):
    print(f"{index}. {book} - {details['author']}")

try:
    choice = int(input("\nEnter the number of the book you want: ")) - 1 # Convert to zero-based index
    number_of_words = int(input("\n How many most common words do you want: "))
    
    if 0 <= choice < len(book_list):  # Ensure valid choice
        selected_book = book_list[choice]
        book_text_url = books[selected_book]["text_link"]  # Get correct book link

        print(f"\nFetching the book: {selected_book}...\n")
        book = requests.get(book_text_url).text  # Fetch the book's text

        # Clean up the text
        book = book.translate({ord(","): "", ord("."): "", ord("["): "", ord("]"): ""})
        words = book.split()
        words = [word.lower() for word in words]

        # Count word frequency
        counter = Counter(words)
        print(f"\n{len(counter.most_common(number_of_words))} most common words in {selected_book}:\n")
        for i, (word, count) in enumerate(counter.most_common(number_of_words), start=1):
            print(f"{i}. {word} - {count} times")
    else:
        print("\nInvalid choice. Please enter a number from the list.")
except ValueError:
    print("\nInvalid input. Please enter a number.")
except requests.exceptions.RequestException as e:
    print("\nError fetching the book. Please check your internet connection.")