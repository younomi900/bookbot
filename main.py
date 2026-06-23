from stats import get_num_words
from stats import char_occurrences
from stats import sort_dictionary
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_book_text():
    with open(sys.argv[1]) as f:
        contents = f.read()
    return contents

def main():
    occurrences = {}

    book = get_book_text()

    words = get_num_words(book)

    print(f"Found {words} total words")

    occurrences = char_occurrences(book)

    sorted = sort_dictionary(occurrences)

    for item in sorted:
        print(f"{item["char"]}: {item["num"]}")

main()
    
