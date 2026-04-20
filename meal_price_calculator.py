"""
For creativity, i added drinks and tip
"""

childrens_meal_price = float(input("What is the price of a childs meal?: "))
adults_meal_price = float(input("What is the price of a adult's meal?: "))
drink_price = float(input("What is the price of a drink?: "))

number_of_children = int(input("Number of children in the cafeteria?: "))
number_of_adults = int(input("Number of adults in the cafeteria?: "))
number_of_drinks = int(input("How many drinks were ordered? "))

childrens_meal_price_subtotal = childrens_meal_price * number_of_children
adults_meal_price_subtotal = adults_meal_price * number_of_adults
drinks_subtotal = drink_price * number_of_drinks

subtotal =  childrens_meal_price_subtotal + adults_meal_price_subtotal + drinks_subtotal

print(f"Subtotal: ${subtotal:.2f}")

sales_tax_rate = float(input("What is the sales tax rate? "))
tip = float(input("Tip amount? "))

sales_tax = subtotal * sales_tax_rate / 100

total = subtotal + sales_tax + tip

print(f"Sales Tax: ${sales_tax:.2f}")
print(f"Tip Amount: ${tip:.2f}")
print(f"Total: ${total:.2f}")

print()
payment_amount = float(input("What is the payment amount? "))
change = payment_amount - total
print(f"Change: ${change:.2f}")