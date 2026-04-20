# this program picks a list of words randomly
# It also limits the player to 10 guesses for an added challenge.
# Also added a line of code that asks the users if they want to continue playing

import random

print("Welcome to the word guessing game!")

keep_playing = "yes"""

while keep_playing == "yes":
    words = ["mosiah", "temple", "moroni", "nephi", "helaman"]
    secret_word = random.choice(words)

    guess_count = 0
    guess = ""

    print("Your hint is: ", end="")
    for letter in secret_word:
        print("_ ", end="")
    print() 

    while guess != secret_word and guess_count < 10:
        print()
        guess = input("What is your guess? ")
        guess = guess.lower()
        guess_count = guess_count + 1

        if len(guess) != len(secret_word):
            print("Sorry, the guess must have the same number of letters as the secret word.")
        else:
            if guess == secret_word:
                print("Congratulations! You guessed it!")
                print("It took you " + str(guess_count) + " guesses.")
                keep_playing = input("Do you wish to continue playing?").lower()
            else:
                new_hint = ""
                for i in range(len(secret_word)):
                    letter_guess = guess[i]
                    letter_secret = secret_word[i]

                    if letter_guess == letter_secret:
                        new_hint = new_hint + letter_guess.upper() + " "
                    elif letter_guess in secret_word:
                        new_hint = new_hint + letter_guess.lower() + " "
                    else:
                        new_hint = new_hint + "_ "
                
                print("Your hint is: " + new_hint)

    if guess_count >= 10 and guess != secret_word:
        print("You ran out of guesses! The word was: " + secret_word)