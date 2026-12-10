# Page's Coffee Co.
# Assignment 8 Part 1

print("================================")
print("    Welcome to Page's Coffee Co.")
print("================================")

customer_name = input("What is your name? ").strip()

while customer_name == "":
    customer_name = input("Please enter your name: ").strip()

print(f"\nHi, {customer_name}! Let's get your coffee started!")

total = 0.00
drink_count = 0
ordering = True
order_items = []

# Continue taking orders until the customer is done
while ordering:

    # Display the coffee menu
    print("\n---------- Coffee Menu ----------")
    print("1. Regular Coffee         $2.50")
    print("2. Vanilla Latte          $4.50")
    print("3. Caramel Macchiato      $5.00")
    print("4. Mocha                  $4.75")
    print("5. White Chocolate Mocha  $5.25")
    print("---------------------------------")

    coffee_choice = input("Which coffee would you like? (1-5): ")

    # Validate the coffee choice
    while coffee_choice not in ("1", "2", "3", "4", "5"):
        print("That is not a valid coffee choice.")
        coffee_choice = input("Please enter a number from 1-5: ")

    # Determine the coffee and its price
    if coffee_choice == "1":
        coffee_name = "Regular Coffee"
        price = 2.50
    elif coffee_choice == "2":
        coffee_name = "Vanilla Latte"
        price = 4.50
    elif coffee_choice == "3":
        coffee_name = "Caramel Macchiato"
        price = 5.00
    elif coffee_choice == "4":
        coffee_name = "Mocha"
        price = 4.75
    else:
        coffee_name = "White Chocolate Mocha"
        price = 5.25

    # Ask if the customer wants hot or iced coffee
    print("\nHow would you like your coffee?")
    print("1. Hot")
    print("2. Iced")

    temperature_choice = input("Enter your choice (1-2): ")

    # Validate the temperature choice
    while temperature_choice not in ("1", "2"):
        print("That is not a valid temperature choice.")
        temperature_choice = input("Please enter 1 or 2: ")

    if temperature_choice == "1":
        temperature = "Hot"
    else:
        temperature = "Iced"

    # Ask the customer to choose a size
    print("\nWhat size would you like?")
    print("1. Small  - No additional cost")
    print("2. Medium - Add $0.50")
    print("3. Large  - Add $1.00")

    size_choice = input("Enter your choice (1-3): ")

    # Validate the size choice
    while size_choice not in ("1", "2", "3"):
        print("That is not a valid size choice.")
        size_choice = input("Please enter a number from 1-3: ")

    if size_choice == "1":
        size = "Small"
    elif size_choice == "2":
        size = "Medium"
        price += 0.50
    else:
        size = "Large"
        price += 1.00

    # Ask if the customer would like anything extra
    print("\nWould you like to add anything extra?")
    print("1. No extras")
    print("2. Vanilla Syrup       - $0.50")
    print("3. Caramel Drizzle     - $0.50")
    print("4. Whipped Cream       - $0.75")
    print("5. Extra Espresso Shot - $1.00")

    extra_choice = input("Enter your choice (1-5): ")

    # Validate the add-on choice
    while extra_choice not in ("1", "2", "3", "4", "5"):
        print("That is not a valid add-on choice.")
        extra_choice = input("Please enter a number from 1-5: ")

    if extra_choice == "1":
        extra = "None"
    elif extra_choice == "2":
        extra = "Vanilla Syrup"
        price += 0.50
    elif extra_choice == "3":
        extra = "Caramel Drizzle"
        price += 0.50
    elif extra_choice == "4":
        extra = "Whipped Cream"
        price += 0.75
    else:
        extra = "Extra Espresso Shot"
        price += 1.00

    # Display the customer's selection
    print(f"\nYou selected a {size} {temperature} {coffee_name}!")
    print(f"Extra: {extra}")
    print(f"Drink price: ${price:.2f}")

    # Update the customer's order total
    total += price
    drink_count += 1

    # Save the drink information for the receipt
    drink_description = f"{size} {temperature} {coffee_name}"
    order_items.append(
        f"{drink_count}. {drink_description}\n"
        f"   Extra: {extra}\n"
        f"   Price: ${price:.2f}"
    )

    print(f"Current order total: ${total:.2f}")

    # Ask if the customer would like another drink
    another_drink = input("\nWould you like another coffee? (y/n): ").strip().lower()

    while another_drink not in ("y", "n"):
        another_drink = input("Please enter y or n: ").strip().lower()

    if another_drink == "n":
        ordering = False

# Display the customer's final receipt
print("\n========================================")
print("           PAGE'S COFFEE CO.")
print("              Order Receipt")
print("========================================")
print(f"Customer: {customer_name}")
print("----------------------------------------")

# Display each drink in the order
for item in order_items:
    print(item)
    print()

print("----------------------------------------")
print(f"Number of drinks: {drink_count}")
print(f"Order total: ${total:.2f}")
print("========================================")
print("Thank you for visiting Page's Coffee Co.!")
print("Have a brew-tiful day!")