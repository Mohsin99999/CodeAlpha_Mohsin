import random

words = ["python", "java", "apple", "grape", "chair"]
word = random.choice(words)

guessed = []
attempts = 6

print("Welcome to Hangman!")

while attempts > 0:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_ "
    print(display)

    if "_" not in display:
        print("🎉 You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed:
        print("Already guessed!")
    elif guess in word:
        guessed.append(guess)
    else:
        attempts -= 1
        print("Wrong guess! Attempts left:", attempts)

if attempts == 0:
    print("💀 Game Over! Word was:", word)
