import random

# Difficulty settings
DIFFICULTY_LEVELS = {
    "easy": {"range": 50, "attempts": 10},
    "medium": {"range": 100, "attempts": 7},
    "hard": {"range": 200, "attempts": 5},
}


def select_difficulty():
    print("\nSelect Difficulty")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choices = {"1": "easy", "2": "medium", "3": "hard"}

    while True:
        choice = input("Enter your choice (1-3): ").strip()

        if choice in choices:
            return choices[choice]

        print("Invalid choice! Please select 1, 2 or 3.")


def play_guessing_game(secret_number, maximum_number, maximum_attempts):

    attempts_used = 0

    print("\nLet's start guessing!")

    while attempts_used < maximum_attempts:

        try:
            guess = int(input("\nEnter your guess: "))

        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        if guess < 1 or guess > maximum_number:
            print(f"Please enter a number between 1 and {maximum_number}.")
            continue

        attempts_used += 1

        if guess == secret_number:
            print("\nCongratulations! You guessed correctly!")
            print("Attempts used:", attempts_used)
            return

        elif guess < secret_number:
            print("Too low! Try a higher number.")

        else:
            print("Too high! Try a lower number.")

        remaining_attempts = maximum_attempts - attempts_used

        print("Attempts remaining:", remaining_attempts)

    print("\nGame Over! You ran out of attempts.")
    print("The correct number was:", secret_number)


def start_game():
    difficulty = select_difficulty()

    settings = DIFFICULTY_LEVELS[difficulty]

    maximum_number = settings["range"]
    maximum_attempts = settings["attempts"]

    secret_number = random.randint(1, maximum_number)

    print("\nDifficulty:", difficulty.upper())
    print("Guess a number between 1 and", maximum_number)
    print("You have", maximum_attempts, "attempts.")
    play_guessing_game(secret_number, maximum_number, maximum_attempts)


# Start application
if __name__ == "__main__":
    start_game()
