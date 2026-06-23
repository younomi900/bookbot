from typing import TypedDict

class CharacterCount(TypedDict):
    char: str
    num: int

def get_num_words(the_book: str) -> int:
    all_words = []
    all_words = the_book.split()
    return len(all_words)

def char_occurrences(book: str) -> dict[str, int]:
    dictionary = {}
    lower_book = book.lower()
    for char in lower_book:
        if char in dictionary:
            dictionary[char] += 1
        else:
            dictionary[char] = 1
    return dictionary

def helper_func(item):
    return item["num"]

def sort_dictionary(dictionary: dict[str, int]) -> list[CharacterCount]:
    sorted_dictionary = []
    for item in dictionary:
        sorted_dictionary.append({"char": item, "num": dictionary[item]})
    sorted_dictionary.sort(reverse=True, key=helper_func)
    return sorted_dictionary