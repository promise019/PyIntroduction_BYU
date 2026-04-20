# Creativity 1: I added quantity so each item can have more than one instead of just one.
# Creativity 2: I tried to make the output look nicer and easier to read by usng appropriate spacing (\n and () where required).
# Creativity 3: I used numbering so users can see item positions more clearly.
# Creativity 4: I used a loop to increase the number count when showing items (human count;s from 1--- not 0---).
# Creativity 5: I added an if statement to check if the user input is an integer or string so our program doesnt crash

items = []
prices = []
quantities = []

user_choice = 0

print("Welcome to the Super Mercado Shopping Cart!")

while user_choice != 5:
    print("\nPlease select one of the following:")
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Compute total")
    print("5. Quit")

    user_input = input("Please enter an action: ").lower()

    if user_input == "quit":
        break

    if not user_input.isdigit():
        print("Invalid input. Please enter a number from 1 to 5.")
        continue

    user_choice = int(user_input)

    if user_choice == 1:
        item = input("What item would you like to add? ")
        price = float(input(f"What is the price of '{item}'? "))
        quantity = int(input(f"How many '{item}' would you like to add? "))

        items.append(item)
        prices.append(price)
        quantities.append(quantity)

        print(f"'{item}' has been added to the cart.")

    elif user_choice == 2:
        print("\nThe contents of the shopping cart are:")

        if len(items) == 0:
            print("Your cart is empty.")
        else:
            for i in range(len(items)):
                print(f"{i+1}. {items[i]} (x{quantities[i]}) - ${prices[i]:.2f}")

    elif user_choice == 3:
        print("\nThe contents of the shopping cart are:")

        if len(items) == 0:
            print("Your cart is empty.")
        else:
            for i in range(len(items)):
                print(f"{i+1}. {items[i]} (x{quantities[i]}) - ${prices[i]:.2f}")

            index = int(input("Which item would you like to remove? "))

            index -= 1

            if 0 <= index < len(items):
                items.pop(index)
                prices.pop(index)
                quantities.pop(index)
                print("Item removed.")
            else:
                print("Sorry, that is not a valid item number.")

    elif user_choice == 4:
        total = 0

        for i in range(len(items)):
            total += prices[i] * quantities[i]

        print(f"\nThe total price of the items in the shopping cart is ${total:.2f}")

print("Thank you for shopping with us. Goodbye.")