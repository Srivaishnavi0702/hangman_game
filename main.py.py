import random

# Importing logo
from hangman_words import word_list
from hangman_art import stages,logo


lives = 6
print(logo)
chosen_word = random.choice(word_list)
print(chosen_word)

# Make empty spaces
placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print("Word to guess: " + placeholder)

# Game starts
game_over = False
correct_letters = []
guessed_letters = []
while not game_over:

    # To tell the user how many lives they have left.
    print(f"****************************{lives}/6 LIVES LEFT****************************")
    guess = input("Guess a letter: ").lower()

    # User has entered a letter they've already guessed.
    if guess in correct_letters:
        print("You already guessed this correct letter: " + guess)
    if guess in guessed_letters:
        print("You already guessed this wrong letter: " + guess)
        print(stages[lives])
        continue

    # Collect the correct letters
    display = ""
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    print("Word to guess: " + display)

    # Reduction of life
    if guess not in chosen_word:
        lives -= 1
        print(f"You guesses {guess}, that's not in the word.You lose a life.")
        guessed_letters.append(guess)
    print(stages[lives])

    # Decide Win or Lose
    if lives == 0:
        game_over = True
        print(f"***********************IT WAS {chosen_word}! YOU LOSE**********************")
    if "_" not in display:
        game_over = True
        print("****************************YOU WIN****************************")
