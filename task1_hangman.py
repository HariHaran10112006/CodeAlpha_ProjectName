"""
TASK 1: HANGMAN GAME
A simple text-based word guessing game.
Concepts: random, while loop, if-else, strings, lists.
"""

import random

words = ["python", "computer", "school", "coding", "program"]
secret_word = random.choice(words)
guessed_letters = []
incorrect_guesses = 0
max_incorrect_guesses = 6

print("Welcome to the Hangman Game!")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses.")

while incorrect_guesses < max_incorrect_guesses:
    displayed_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            displayed_word += letter + " "
        else:
            displayed_word += "_ "

    print("\nWord:", displayed_word.strip())
    print("Incorrect guesses:", incorrect_guesses, "/", max_incorrect_guesses)

    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You guessed the word:", secret_word)
        break

    guess = input("Enter one letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter exactly one alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try another one.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")

else:
    print("\nGame over! The word was:", secret_word)

print("Thank you for playing!")
