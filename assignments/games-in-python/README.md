
# 📘 Assignment: Games in Python

## 🎯 Objective

Build a playable Hangman word-guessing game while practicing Python strings, loops, conditionals, and user input.

## 📝 Tasks

### 🛠️ Set Up the Hidden Word

#### Description
Create a list of possible words and randomly choose one for each game. Represent the word to the player using underscores for unrevealed letters.

#### Requirements
Completed program should:

- Import the `random` module and store at least five words in a predefined list.
- Randomly select one word for the game.
- Convert the selected word to lowercase.
- Display the hidden word in `_` format, with spaces between underscores.

### 🛠️ Process Player Guesses

#### Description
Prompt the player to guess one letter at a time and update the displayed word with every correct guess.

#### Requirements
Completed program should:

- Ask the player to enter a letter using `input()`.
- Accept guesses in uppercase or lowercase.
- Reveal every matching letter in the hidden word.
- Tell the player whether a guess is correct or incorrect.
- Keep track of letters that have already been guessed.

### 🛠️ Finish the Game

#### Description
Continue the guessing loop until the player reveals the full word or runs out of attempts.

#### Requirements
Completed program should:

- Track the number of incorrect guesses remaining.
- End the game when all letters are revealed or no attempts remain.
- Display a clear win message and the completed word when the player succeeds.
- Display a clear loss message and the hidden word when the player runs out of attempts.
