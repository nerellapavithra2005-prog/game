import random

# Predefined list of words
words = ["apple", "banana", "cherry", "grapes", "orange"]

# Randomly choose a word
word = random.choice(words)
guessed_letters = []
attempts = 6
display_word = ["_"] * len(word)

print("Welcome to Hangman!")
print("Guess the word letter by letter.")
print("You have 6 incorrect guesses allowed.\n")

while attempts > 0:
    print("Word: " + " ".join(display_word))
    print(f"Guessed letters: {', '.join(guessed_letters)}")
    guess = input("Enter a letter: ").lower()

    # Check valid input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!\n")
        continue

    guessed_letters.append(guess)

    # Check if guess is in word
    if guess in word:
        print("Good guess!\n")
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess
        if "_" not in display_word:
            print("🎉 Congratulations! You guessed the word:", word)
            break
    else:
        attempts -= 1
        print(f"Wrong guess! You have {attempts} attempts left.\n")

if "_" in display_word:
    print("❌ Out of attempts! The word was:", word)
