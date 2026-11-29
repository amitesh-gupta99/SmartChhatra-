# utils.py
# Shared helper functions. Every team member's module imports these,
# so all four features handle wrong input in the same way.

from datetime import datetime


def get_text(prompt):
    """Keep asking until the user types something that is not empty."""
    while True:
        text = input(prompt).strip()      # strip() removes spaces at both ends
        if text != "":
            return text
        print("This cannot be empty. Try again.")


def get_int(prompt, low, high):
    """Keep asking until the user types a whole number between low and high."""
    while True:
        try:
            number = int(input(prompt))   # int() fails if the text is not a number
        except ValueError:
            print("Please enter a whole number.")
            continue                      # jump back to the start of the loop
        if low <= number <= high:
            return number
        print("Enter a number between", low, "and", high)


def get_float(prompt, low, high):
    """Same as get_int but allows decimals, for example 1.5 hours."""
    while True:
        try:
            number = float(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue
        if low <= number <= high:
            return number
        print("Enter a number between", low, "and", high)


def get_date(prompt):
    """Keep asking until the user types a real date in dd-mm-yyyy format."""
    while True:
        text = input(prompt).strip()
        try:
            datetime.strptime(text, "%d-%m-%Y")   # raises ValueError if invalid
            return text
        except ValueError:
            print("Wrong date. Use dd-mm-yyyy, for example 20-11-2026.")


def get_choice(prompt, options):
    """Keep asking until the user types one of the allowed words."""
    while True:
        text = input(prompt).strip().lower()
        if text in options:
            return text
        print("Choose one of:", ", ".join(options))
