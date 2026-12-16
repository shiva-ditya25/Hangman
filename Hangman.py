import random

words = ["python", "apple", "planet", "guitar", "school"]

hints = {
    "python": "A popular programming language",
    "apple": "A fruit that can be red or green",
    "planet": "Earth is one of these",
    "guitar": "A musical instrument with strings",
    "school": "A place where students learn"
}
message = "welcome to the game of hangman"
print(message)
print("your message",file=open("output.txt","a"))

while True:  # Starts a new round
    secret_word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0
    hint_used = False  # Reset hint availability for this round

    while incorrect_guesses < 6:  # Guessing loop
        displayed_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                displayed_word += letter + " "
            else:
                displayed_word += "_ "

        print("\nWord:", displayed_word.strip())
        print("Incorrect guesses remaining:", 6 - incorrect_guesses)

        if all(letter in guessed_letters for letter in secret_word):
            print("You guessed the word! You win!")
            break

        # Type "hint" here to see the hint instead of guessing a letter
        guess = input("Guess a letter, or type 'hint': ").lower()

        # Hint code goes immediately after the input line
        if guess == "hint":
            if not hint_used:
                print("Hint:", hints[secret_word])
                hint_used = True
            else:
                print("You have already used your hint.")
            continue

        # Normal letter-guessing code goes after the hint check
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one letter, or type 'hint'.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            incorrect_guesses += 1
            print("Incorrect guess.")

    else:
        print(f"\nYou ran out of guesses. The word was '{secret_word}'.")

    # Try-again code goes after the guessing loop, still inside the outer loop
    play_again = input("\nWould you like to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        break
    