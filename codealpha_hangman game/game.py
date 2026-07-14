
import random

def play_hangman():
    # 1. List of 5 predefined words
    words = ["python", "developer", "coding", "hangman", "function"]
    secret_word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect_guesses = 6

    print("Welcome to Hangman!")

    # 2. Game loop
    while incorrect_guesses < max_incorrect_guesses:
        # Display current word state (e.g., p _ t h _ n)
        display_word = [letter if letter in guessed_letters else "_" for letter in secret_word]
        print("\nWord:", " ".join(display_word))
        
        # 3. Get player input
        guess = input("Guess a letter: ").lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetical letter.")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue

        guessed_letters.append(guess)

        # 4. Check if guess is correct or incorrect
        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            remaining_lives = max_incorrect_guesses - incorrect_guesses
            print(f"Sorry, '{guess}' is not in the word. You have {remaining_lives} lives left.")

        # 5. Check for win condition
        if "_" not in [letter if letter in guessed_letters else "_" for letter in secret_word]:
            print(f"\nCongratulations! You guessed the word: {secret_word}")
            break

    # 6. Check for lose condition
    if incorrect_guesses == max_incorrect_guesses:
        print(f"\nGame Over! You ran out of lives. The word was: {secret_word}")

# Run the game
if __name__ == "__main__":
    play_hangman()
