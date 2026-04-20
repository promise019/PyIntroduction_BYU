# i made sure the user knows the rules before starting the game
# i used comments so as not to confuse myself of where i left off
# used .lower() method to convert all input to lower case and check it against my options in the if/else block


print("RULES: Please all the choice you are to make are in CAPITAL LETTERS and choose only one")
print("Enjoy your adventure and have fun as you proceed through the game!")
print("Show this game to at least two other people and let them make their own choices.") 
print("Compare how their adventures turn out – will they survive the Sequal or meet their doom?")
print()

#Ask the user a question

choice1 = input("A: ANSWER, B: IGNORE, or C: PROVOKE? ").lower()

# ANSWER 
if choice1 == "answer":
    print("The voice says, 'I am standing in your backyard.' You hear a floorboard creak.")
    choice2 = input("Do you RUN to the kitchen, CLIMB the stairs, or HIDE in the pantry? ").lower()

    if choice2 == "run":
        choice3 = input("You reach the kitchen. Do you grab the CHEF knife or the PARING knife? ").lower()
        
        if choice3 == "chef":
            print("The heavy blade scares the intruder away. You survive!")
            
        else:
            print("The knife is too small to help. You were caught. Game Over.")
            
    elif choice2 == "climb":
        choice3 = input("You are upstairs. Do you hide under the BED or in the CLOSET? ").lower()
        
        if choice3 == "closet":
            print("You stay silent until the police arrive. You are safe!")
            
        else:
            print("That was the first place he looked. Game Over.")
            
    elif choice2 == "hide":
        choice3 = input("You are in the pantry. Do you stay STILL or KICK the door to surprise him? ").lower()
        if choice3 == "still":
            print("He walks right past you. You live to see another day!")
            
        else:
            print("You tripped on a can of soup! The noise gave you away. Game Over.")
    else:
        print("You hesitated too long. Game Over.")

# IGNORE
elif choice1 == "ignore":
    print("You hear a heavy thud against the basement door!")
    choice2 = input("Do you FIGHT with a trophy, ESCAPE the house, or BARRICADE the door? ").lower()
    

    if choice2 == "fight":
        choice3 = input("You're at the stairs. Do you SHOUT a warning or CREEP down silently? ").lower()
        print()
        if choice3 == "creep":
            print("You knock the intruder out with the trophy! You are a hero.")
            
        else:
            print("Your shouting let him know exactly where you were. Game Over.")
            
    elif choice2 == "escape":
        choice3 = input("You're outside. Do you run to the WOODS or the NEIGHBOR'S house? ").lower()
        
        if choice3 == "neighbor":
            print("They let you in and call the cops. You survived!")
            
        else:
            print("It's too dark in the woods. You got lost and caught. Game Over.")
            
    elif choice2 == "barricade":
        choice3 = input("The door is breaking! Do you PUSH the table or ABANDON it and run? ").lower()
        print()
        if choice3 == "push":
            print("You held the line until help arrived. Great job!")
            print()
        else:
            print("He burst through before you could reach the exit. Game Over.")
    else:
        print("Indecision is deadly in a horror movie. Game Over.")

# PROVOKE
elif choice1 == "provoke":
    print("The voice goes cold. 'Wrong answer!' The power cuts out.")
    print()

    choice2 = input("Find a FLASHLIGHT, check the CIRCUIT, or use your PHONE? ").lower()
    print()

    if choice2 == "flashlight":
        choice3 = input("The beam is weak. Do you keep WALKING or SHINE it in his eyes? ").lower()
        print()

        if choice3 == "shine":
            print("The light blinded him long enough for you to get away!")
            print()
        else:
            print("You walked right into a trap. Game Over.")
            
    elif choice2 == "circuit":
        choice3 = input("You reach the garage. Do you flip the MAIN switch or SHIELD with the door? ").lower()
        print()
        if choice3 == "main":
            print("The lights blinded the killer! You escaped in the confusion.")
            print()
        else:
            print("The door didn't protect you from the back. Game Over.")
            
    elif choice2 == "phone":
        choice3 = input("No signal! Do you DIAL 911 anyway or use the CAMERA flash? ").lower()
        if choice3 == "camera":
            print()
            print("The bright flash disoriented him! You escaped!")
        else:
            print("The emergency call didn't go through in time. Game Over.")
    else:
        print("The darkness was too much to handle. Game Over.")

else:
    print("Invalid answer. The Answers are in CAPITAL letters")