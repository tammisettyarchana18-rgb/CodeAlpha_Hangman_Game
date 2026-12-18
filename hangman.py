
import random

# Hangman Game
words = ["python", "computer", "developer", "programming", "keyboard"]

HANGMAN_PICS = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]


def play_hangman():

    secret_word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("       WELCOME TO HANGMAN")
    print("================================")
    print("\nGuess the hidden word!")
    print("You have 6 incorrect attempts.")

    while wrong_guesses < max_attempts:

        print(HANGMAN_PICS[wrong_guesses])

        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)
        print("Guessed letters:", guessed_letters)
        print("Remaining attempts:", max_attempts - wrong_guesses)

        if all(letter in guessed_letters for letter in secret_word):
            print("\nCONGRATULATIONS! YOU WON!")
            print("The correct word was:", secret_word)
            break

        guess = input("\nEnter one letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter!")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess! Great job!")
        else:
            wrong_guesses += 1
            print("Wrong guess! Try again.")

    else:
        print(HANGMAN_PICS[wrong_guesses])
        print("\nGAME OVER! YOU LOST!")
        print("The correct word was:", secret_word)

    print("\nThank you for playing Hangman!")


while True:

    play_hangman()

    play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()

    if play_again != "yes":
        print("\nThanks for playing! Goodbye!")
        break
