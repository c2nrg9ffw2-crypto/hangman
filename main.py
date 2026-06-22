import random

WORDS = (
    "python", "hangman", "keyboard", "jungle", "wizard",
    "blanket", "crystal", "dolphin", "eclipse", "factory",
    "glacier", "harmony", "island", "journey", "lantern",
)

MAX_WRONG = 6

STAGES = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========""",
]


def display(word, guessed, wrong):
    masked = " ".join(ch if ch in guessed else "_" for ch in word)
    sorted_guessed = ", ".join(sorted(guessed)) if guessed else "-"
    print(STAGES[wrong])
    print(f"Word:    {masked}")
    print(f"Guessed: {sorted_guessed}")


def play():
    word = random.choice(WORDS)
    guessed = set()
    wrong = 0

    print("\n--- New Game ---")
    display(word, guessed, wrong)

    while True:
        raw = input("Guess a letter: ").strip().lower()

        if len(raw) != 1 or not raw.isalpha():
            print("Please enter a single letter.")
            continue
        if raw in guessed:
            print(f"You already guessed '{raw}'. Try a different letter.")
            continue

        guessed.add(raw)
        if raw not in word:
            wrong += 1

        display(word, guessed, wrong)

        if all(ch in guessed for ch in word):
            print(f"You win! The word was '{word}'.")
            return
        if wrong == MAX_WRONG:
            print(f"You lose! The word was '{word}'.")
            return


def main():
    while True:
        play()
        if input("Play again? (y/n): ").strip().lower() != "y":
            break


if __name__ == "__main__":
    main()
