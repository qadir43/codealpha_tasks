# TASK 1: Hangman Game
import random

# List of planets
word_list = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Uranus", "Neptune"]

# Randomly select a word and convert to lowercase
word = random.choice(word_list).lower()

guessed_letters = []

attempts = 7

# Create blanks for display
display = ["_"] * len(word)

# Start the game loop
while attempts > 0:
    print("\nWord: " + " ".join(display))
    guess = input("Enter a letter: ").lower()
    
    if guess in guessed_letters:
        print("You already guessed this letter. Please guess another letter.")
        continue  # skip to next iteration

    guessed_letters.append(guess)

    if guess in word:
        for index, letter in enumerate(word):
            if letter == guess:
                display[index] = guess  # reveal the guessed letter
        print(f"Good job! '{guess}' is in the word.")
    else:
        attempts -= 1
        print(f"Wrong guess! Remaining attempts: {attempts}")

    # Check if player has guessed the full word
    if "_" not in display:
        print("\nCongratulations! You guessed the word:", word)
        break  # exit loop if word is complete

if "_" in display:
    print("\nGame Over! The word was:", word)