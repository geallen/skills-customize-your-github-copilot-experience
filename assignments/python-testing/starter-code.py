"""Small functions to practice testing with Python's unittest module."""


def is_even(number):
    """Return True when number is even."""
    return number % 2 == 0


def count_vowels(text):
    """Return the number of vowels in text, ignoring letter case."""
    vowels = "aeiou"
    return sum(1 for character in text.lower() if character in vowels)


def is_passing(score):
    """Return True when score meets the passing mark of 60."""
    return score > 60
