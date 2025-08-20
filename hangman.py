import random

# Predefined list of words
words = ["python", "java", "hangman", "program", "random"]

# Randomly choose a word
word = random.choice(words)
guessed = ["_"] * len(word)  # display as underscores
attempts = 6
guessed_letters = []

print("🎯 Welcome to Hangman!")
print("Guess the word:", " ".join(guessed))

while attempts > 0 and "_" in guessed:
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single valid letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct guess!")
        # Reveal positions of the guessed letter
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        attempts -= 1
        print(f"❌ Wrong guess! Attempts left: {attempts}")

    print("Word:", " ".join(guessed))
    print("Guessed letters:", " ".join(guessed_letters))

# Game result
if "_" not in guessed:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("💀 Out of attempts! The word was:", word)
