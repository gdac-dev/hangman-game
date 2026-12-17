# 🎯 Hangman Word Guessing Game (Console)

An interactive, modular **terminal-based Hangman game** written in Python 3.
Guess the hidden word letter by letter before the ASCII gallows is complete. You have **6 wrong guesses** to find it.

> Internship Task 1 · Datheon Program Tasks & Milestones

---

## 📋 Features

- 🎲 **Random word selection** from an English word list (`words.txt`) using `random.choice()`
- 🔤 **Masked word display** that reveals correct letters as you go (e.g. `_ Y _ H O _ `)
- 🪢 **ASCII gallows art** that updates with each wrong guess (7 stages)
- 🧠 **Tracks guessed letters** with Python sets: correct and wrong letters are shown separately
- 🚫 **No duplicate penalty**: repeating a letter or typing invalid input never costs an attempt
- 🏆 **Victory and defeat screens** that reveal the word
- 🔁 **Play again** option with a running win/loss score
- 🛡️ **Fallback word list**, so the game still runs if `words.txt` is missing
- 🧹 Clean exit on `Ctrl + C`

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Programming language |
| `random` (standard library) | Random word selection |
| `os` (standard library) | Clearing the screen, locating the word file |
| PyCharm / VS Code | Development environment |

No external packages are needed.

---

## 📁 Project Structure

```
hangman-game/
├── hangman.py      # Main game source code
├── words.txt       # English word list (one word per line)
├── README.md       # Project documentation
└── .gitignore      # Files Git should ignore
```

---

## 🚀 How to Run

1. **Install Python 3** (3.8 or newer) from [python.org](https://www.python.org/downloads/).
2. **Clone the repository**
   ```bash
   git clone https://github.com/gdac-dev/hangman-game.git
   cd hangman-game
   ```
3. **Run the game**
   ```bash
   python hangman.py
   ```
   *(On macOS/Linux you may need `python3 hangman.py`.)*

---

## 🎮 How to Play

1. The computer picks a secret word and shows it as underscores.
2. Type **one letter** and press **Enter**.
3. A correct letter is revealed in every position where it appears.
4. A wrong letter adds a body part to the gallows.
5. **Win** by revealing the whole word. **Lose** after 6 wrong guesses.

### Sample Gameplay

```
========================================
        H A N G M A N
========================================

     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========

  Word:    _ A _ _ A B _ E

  Wrong guesses: C Q Z
  Attempts left: 3

  Guess a letter: E
  You already tried 'E'. No penalty - pick another.
```

---

## 🧩 Code Overview

The program is split into small, single-purpose functions:

| Function | Responsibility |
|----------|----------------|
| `load_words()` | Reads and filters `words.txt` (falls back to a built-in list) |
| `choose_word()` | Picks a random secret word |
| `get_masked_word()` | Builds the `_ A _ H E O N` display string |
| `display_board()` | Draws the gallows, word, and guessed letters |
| `get_guess()` | Validates input and prevents duplicate penalties |
| `play_round()` | Runs one full game and decides win or loss |
| `show_victory()` / `show_defeat()` | End-of-game screens |
| `ask_play_again()` | Asks whether to replay |
| `main()` | Entry point: game loop and scoreboard |

---

## 📚 Concepts Practised

String manipulation · Control flow (`while`, `if/elif/else`) · Sets · List comprehensions · Functions and modular design · File handling · Exception handling · Input validation

---

## 👤 Author

**ARSENE DEMENOU**
- GitHub: (https://github.com/gdac-dev)
- LinkedIn: (https://linkedin.com/in/arsene-demenou)
