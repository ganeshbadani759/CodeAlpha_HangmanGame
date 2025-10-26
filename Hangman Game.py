import random
word_list = ['apple', 'robot', 'train', 'party', 'house']
secret_word = random.choice(word_list)
guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6

print("Welcome to Hangman!")
print(f"The word has {len(secret_word)} letters.")

display_word = ['_' for _ in secret_word]

while incorrect_guesses < max_incorrect and '_' in display_word:
    print("\nWord:", ' '.join(display_word))
    print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please guess a single letter (a-z).")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)
    if guess in secret_word:
        print(f"Good job! '{guess}' is in the word.")
        for idx, letter in enumerate(secret_word):
            if letter == guess:
                display_word[idx] = guess
    else:
        print(f"Sorry, '{guess}' is not in the word.")
        incorrect_guesses += 1

if '_' not in display_word:
    print("\nCongratulations! You guessed the word:", secret_word)
else:
    print("\nGame Over. The word was:", secret_word)
