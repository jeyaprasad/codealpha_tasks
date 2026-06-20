import random

def play_hangman():
    # Predefined list of 5 words
    words = ["python", "coding", "program", "banana", "laptop"]
    secret_word = random.choice(words)
    
    guessed_letters = set()
    incorrect_guesses = 0
    max_turns = 6

    print("--- Welcome to Hangman! ---")

    while incorrect_guesses < max_turns:
        # Build the current display word (e.g., p _ t h o _ )
        display_word = []
        for letter in secret_word:
            if letter in guessed_letters:
                display_word.append(letter)
            else:
                display_word.append("_")
        
        current_state = " ".join(display_word)
        print(f"\nWord: {current_state}")
        print(f"Guesses left: {max_turns - incorrect_guesses}")
        
        # Check for win condition
        if "_" not in display_word:
            print("🎉 Congratulations! You guessed the word correctly!")
            break

        # Get user guess
        guess = input("Guess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Invalid input. Please type a single letter.")
            continue
        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try another one.")
            continue

        # Add to guessed list
        guessed_letters.add(guess)

        # Evaluate guess
        if guess in secret_word:
            print(f"✅ Good job! '{guess}' is in the word.")
        else:
            print(f"❌ Oops! '{guess}' is not in the word.")
            incorrect_guesses += 1
            
    else:
        # Runs only if the while loop finishes naturally without breaking (Loss condition)
        print(f"\n💀 Game Over! You ran out of guesses. The word was '{secret_word}'.")

if __name__ == "__main__":
    play_hangman()