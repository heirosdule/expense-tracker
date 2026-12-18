
# Project: Expense Tracker - Installment 7
# Author: Heirosdule Nadala
# Expense tracker with functions, saved expenses, and error handling

def print_banner():
    """Display the expense tracker banner."""
    print("=" * 40)
    print(" " * 10 + "EXPENSE TRACKER")
    print(" " * 5 + "Know where your money goes.")
    print("=" * 40)
    print()


def print_menu():
    """Display the main menu."""
    print("MAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Display the closing message."""
    print("-" * 40)
    print("Made by:", name, "|  Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the expense size message."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
<<<<<<< HEAD
        print("  Please choose 1, 2, 3 or 4.")
=======
        return "Small expense."


def ask_number(prompt):
    """Ask until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from the CSV file."""
    expenses = []

    try:
        file = open("expenses.csv", "r")

        for line in file:
            line = line.strip()

            if line == "":
                continue

            parts = line.split(",")

            expense = {
                "item": parts[0],
                "amount": float(parts[1]),
                "category": parts[2]
            }

            expenses.append(expense)

        file.close()
        print("Loaded", len(expenses), "saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Save all expenses to the CSV file."""
    file = open("expenses.csv", "w")

    for expense in expenses:
        file.write(
            expense["item"] + "," +
            str(expense["amount"]) + "," +
            expense["category"] + "\n"
        )

    file.close()


def add_expense(expenses):
    """Ask for expense details and save the new expense."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print("  " + size_message(amount))

    save_expenses(expenses)


def show_expenses(expenses):
    """Display all saved expenses."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        count = 1

        for expense in expenses:
            print(
                "  " + str(count) + ". " +
                expense["item"] + " (" +
                expense["category"] + "):\t$" +
                f"{expense['amount']:.2f}"
            )

            count = count + 1


def show_total(expenses, tax_percent, budget):
    """Calculate and display expense totals."""
    subtotal = 0
    count = len(expenses)

    for expense in expenses:
        subtotal = subtotal + expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    print("  Expenses:     " + str(count))
    print("  Subtotal:     " + f"${subtotal:.2f}")
    print("  Tax (" + str(tax_percent) + "%):  " + f"${tax:.2f}")
    print("  Grand total:  " + f"${total:.2f}")

    if total > budget:
        print("  Over budget by " + f"${total - budget:.2f}" + "!")
    elif total > budget * 0.9:
        print("  Careful: only " + f"${budget - total:.2f}" + " left.")
    else:
        print("  Within budget. " + f"${budget - total:.2f}" + " left.")


def main():
    """Run the complete expense tracker."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print("Welcome,", name + "!")
    print()

    while True:
        print_menu()

        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print("Goodbye,", name + "!")
            print_footer(name)
            break

        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
>>>>>>> a687bf2 (Installment 7: remembers and never crashes)
