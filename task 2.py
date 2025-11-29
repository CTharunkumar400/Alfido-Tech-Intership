#!/usr/bin/env python3
"""
Number Guessing Game
- Computer picks a random integer between 1 and 100.
- Player guesses until they find the number.
- Provides hints ("higher"/"lower") and counts attempts.
- Difficulty option changes max attempts (None = unlimited).
- Safe input handling and graceful exit.
"""

import random

def choose_difficulty():
    """
    Let the user pick a difficulty. Returns max_attempts (int or None).
    Easy: 15 attempts
    Medium: 10 attempts
    Hard: 5 attempts
    Unlimited: None
    """
    choices = {
        "easy": 15,
        "medium": 10,
        "hard": 5,
        "unlimited": None
    }
    prompt = "Choose difficulty (easy / medium / hard / unlimited) [medium]: "
    while True:
        choice = input(prompt).strip().lower()
        if choice == "":
            return choices["medium"]
        if choice in choices:
            return choices[choice]
        print("Invalid choice. Try: easy, medium, hard, or unlimited.")

def get_valid_guess(low=1, high=100):
    """Prompt the user for an integer guess between low and high (inclusive)."""
    while True:
        s = input(f"Enter your guess ({low}-{high}): ").strip()
        try:
            guess = int(s)
            if low <= guess <= high:
                return guess
            print(f"Please enter a number between {low} and {high}.")
        except ValueError:
            print("That's not a valid integer. Try again.")

def play_round(low=1, high=100, max_attempts=None):
    """
    Play a single round. Returns tuple (won: bool, attempts_used: int).
    If max_attempts is None the player has unlimited attempts.
    """
    secret = random.randint(low, high)
    attempts = 0

    print(f"\nI'm thinking of a number between {low} and {high}.")
    if max_attempts is None:
        print("You have unlimited attempts. Good luck!")
    else:
        print(f"You have {max_attempts} attempts to guess it. Good luck!")

    while True:
        if max_attempts is not None and attempts >= max_attempts:
            print(f"\nOut of attempts — the number was {secret}.")
            return False, attempts

        try:
            guess = get_valid_guess(low, high)
        except (KeyboardInterrupt, EOFError):
            print("\nInput interrupted. Exiting the round.")
            return False, attempts

        attempts += 1

        if guess == secret:
            print(f"Correct! You found it in {attempts} attempt{'s' if attempts != 1 else ''}.")
            return True, attempts

        # Helpful hint logic:
        diff = abs(secret - guess)
        if guess < secret:
            hint = "higher"
        else:
            hint = "lower"

        # Add an extra hint for close/far guesses
        if diff <= 2:
            closeness = " (very close!)"
        elif diff <= 5:
            closeness = " (close)"
        elif diff <= 15:
            closeness = " (not too far)"
        else:
            closeness = " (far)"

        remaining = f" — {max_attempts - attempts} attempts left." if max_attempts is not None else ""
        print(f"Try {hint}{closeness}{remaining}")

def main():
    print("=== Number Guessing Game ===")
    best_score = None  # fewest attempts to win

    while True:
        max_attempts = choose_difficulty()
        won, attempts = play_round(max_attempts=max_attempts)

        if won:
            if best_score is None or attempts < best_score:
                best_score = attempts
                print("New best score! 🎉")
            else:
                print(f"Your best is {best_score} attempts.")
        else:
            if best_score is not None:
                print(f"Your best score so far is {best_score} attempts.")

        # Replay?
        while True:
            again = input("\nPlay again? (y/n) [y]: ").strip().lower()
            if again == "" or again in ("y", "yes"):
                break  # outer while will repeat
            if again in ("n", "no"):
                print("Thanks for playing — bye!")
                return
            print("Please answer 'y' or 'n'.")

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nGoodbye! (interrupted)")
