import os
import random

# 1. Constants

MAX_MISTAKES = 6
WORDS_FILE = "words.txt"

# One drawing per number of mistakes: index 0 = no mistakes, 6 = dead.
HANGMAN_STAGES = [
    r"""
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
    /|\  |
         |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
    /|\  |
    / \  |
         |
    =========""",
]

# 2. HELPER FUNCTIONS

def clear_screen():
    """Clear the terminal (cls on Windows, clear on macOS/Linux)."""
    os.system("cls" if os.name == "nt" else "clear")

def load_words(filename=WORDS_FILE):
    """Read words from a text file (one word per line).

    Keeps only purely alphabetic words of 4-12 letters so the game is
    playable. The file must be in the same folder as this script.
    """
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
    with open(path, "r", encoding="utf-8") as file:
        words = [
            line.strip().lower()
            for line in file
            if line.strip().isalpha() and 4 <= len(line.strip()) <= 12
        ]
    return words

def choose_word(words):
    """Pick one random secret word and return it in UPPERCASE."""
    return random.choice(words).upper()

def get_masked_word(secret_word, correct_letters):
    """Return the word with unguessed letters hidden, e.g. '_ Y _ H O _ '."""
    return " ".join(
        letter if letter in correct_letters else "_" for letter in secret_word
    )

def display_board(secret_word, correct_letters, wrong_letters):
    """Draw the gallows, the masked word and the letters tried so far."""
    clear_screen()
    print("=" * 40)
    print("        H A N G M A N")
    print("=" * 40)
    print(HANGMAN_STAGES[len(wrong_letters)])
    print()
    print("  Word:   ", get_masked_word(secret_word, correct_letters))
    print()
    print("  Wrong guesses:", " ".join(sorted(wrong_letters)) or "-")
    print(f"  Attempts left: {MAX_MISTAKES - len(wrong_letters)}")
    print()

def get_guess(already_guessed):
    """Ask until the player types ONE new letter. Return it in uppercase.

    Invalid input or a repeated letter just asks again, so the player
    never loses an attempt for it (no duplicate penalty).
    """
    while True:
        guess = input("  Guess a letter: ").strip().upper()

        if len(guess) != 1:
            print("  Please enter exactly ONE letter.")
        elif not guess.isalpha():
            print("  That is not a letter. Try again.")
        elif guess in already_guessed:
            print(f"  You already tried '{guess}'. No penalty - pick another.")
        else:
            return guess

# 3. GAME LOGIC

def play_round(words):
    """Play one full game. Return True if the player wins, False otherwise."""
    secret_word = choose_word(words)
    correct_letters = set()   # letters guessed that ARE in the word
    wrong_letters = set()     # letters guessed that are NOT in the word

    while True:
        display_board(secret_word, correct_letters, wrong_letters)

        guess = get_guess(correct_letters | wrong_letters)

        if guess in secret_word:
            correct_letters.add(guess)
        else:
            wrong_letters.add(guess)

        # Win: every letter of the word has been found.
        if set(secret_word) <= correct_letters:
            display_board(secret_word, correct_letters, wrong_letters)
            show_victory(secret_word, len(wrong_letters))
            return True

        # Lose: the gallows is complete.
        if len(wrong_letters) >= MAX_MISTAKES:
            display_board(secret_word, correct_letters, wrong_letters)
            show_defeat(secret_word)
            return False

def show_victory(secret_word, mistakes):
    print("*" * 40)
    print("   CONGRATULATIONS - YOU WIN!")
    print(f"   The word was: {secret_word}")
    print(f"   Mistakes made: {mistakes}/{MAX_MISTAKES}")
    print("*" * 40)

def show_defeat(secret_word):
    print("#" * 40)
    print("   GAME OVER - YOU WERE HANGED!")
    print(f"   The word was: {secret_word}")
    print("#" * 40)

def ask_play_again():
    """Return True if the player wants another round."""
    while True:
        answer = input("\nPlay again? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please type 'y' or 'n'.")

# 4. ENTRY POINT

def main():
    words = load_words()
    wins = losses = 0

    while True:
        if play_round(words):
            wins += 1
        else:
            losses += 1
        print(f"\nScore -> Wins: {wins} | Losses: {losses}")

        if not ask_play_again():
            print("\nThanks for playing Hangman. Goodbye!")
            break

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nGame interrupted. Goodbye!")