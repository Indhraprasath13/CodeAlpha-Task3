import random

words = ["python", "coding", "intern", "alpha", "script"]
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_guesses = 6

print("Welcome to Hangman Game!")
print("_ " * len(word))

while wrong_guesses < max_guesses:
    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        wrong_guesses += 1
        print("Wrong guess!")
    else:
        print("Good guess!")

    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print(display_word)
    print("Wrong guesses left:", max_guesses - wrong_guesses)

    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word correctly.")
        break

if wrong_guesses == max_guesses:
    print("❌ Game Over! The word was:", word)
