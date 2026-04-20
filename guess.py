import random

keep_playing = "yes"

while keep_playing == "yes":
    secret_number = random.randint(1,100)
    # print(secret_number)

    guess = -1
    guess_count = 0

    while guess != secret_number:
        guess =int(input("what is your guess? "))
        guess_count = guess_count + 1
        if guess < secret_number:
            print("higher")
        elif guess > secret_number:
            print("lower")
        else:
            print("you guessed right")


    if guess_count == 1:
        print(f"it took you {guess_count} guess")
    else :
        print(f"it took you {guess_count} guesses")


    keep_playing = input("Would you like to play again (yes/no) ? ").lower()