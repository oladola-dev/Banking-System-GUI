
# from cs50 import get_string

# answer = get_string("What's your name? ")
# # print("hello, answer")
# print(f"hello, {answer}")

# speller.py

words = set()

def load(dictionary):
    """
    Loads dictionary file into a set for quick lookup.
    Each word is stored in lowercase.
    """
    try:
        with open(dictionary, "r") as file:
            for line in file:
                word = line.strip().lower()
                words.add(word)
        return True
    except FileNotFoundError:
        print("Could not open the dictionary file.")
        return False

def check(word):
    """
    Returns True if word is in dictionary set, False otherwise.
    Case-insensitive check.
    """
    return word.lower() in words

def size():
    """
    Returns the number of words loaded from the dictionary.
    """
    return len(words)

def unload():
    """
    Unloads dictionary from memory (clears the set).
    """
    words.clear()
    return True

import speller

if speller.load("dictionary.txt"):
    print("Dictionary loaded.")
    print("Size:", speller.size())

    text = "I ate an Apple and a mango".split()
    for word in text:
        cleaned = ''.join(filter(str.isalpha, word))  # Remove punctuation
        if not speller.check(cleaned):
            print(f"Misspelled: {cleaned}")
        else:
            print(f"Correct: {cleaned}")

    speller.unload()
else:
    print("Failed to load dictionary.")