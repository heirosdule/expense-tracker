# Project: Expense Tracker - Installment 5
# Author: Heirosdule Nadala
# Expense tracker with working menu

print("=" * 40)
print(" " * 10 + "EXPENSE TRACKER")
print(" " * 5 + "Know where your money goes.")
print("=" * 40)
print()


name = input("What's your name? ")
tax_percent = float(input("Tax rate %? "))
budget = float(input("Your budget? "))

print("Welcome,", name + "!")
print()

subtotal = 0
count = 0

while True:
    
    print("MAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses (coming soon)")
    print("  [3] Show total spent")
    print("  [4] Exit")
    
    choice = input("Choose 1-4: ")

    if choice == "1":
        amount = float(input("Amount? "))

       
        if amount > 200:
            print("  Huge expense - are you sure?")
        elif amount > 100:
            print("  Big expense.")
        elif amount > 50:
            print("  Moderate expense.")
        else:
            print("  Small expense.")

        subtotal = subtotal + amount
        count = count + 1

    elif choice == "2":
        print("  Coming soon: the tracker can't remember each item yet.")

    elif choice == "3":
        tax = subtotal * (tax_percent / 100)
        total = subtotal + tax

        print("  Expenses:     " + str(count))
        print("  Subtotal:     $" + str(subtotal))
        print("  Tax (" + str(tax_percent) + "%):  $" + str(tax))
        print("  Grand total:  $" + str(total))

       
        if total > budget:
            print("  Over budget by $" + str(total - budget) + "!")
        elif total > budget * 0.9:
            print("  Careful: only $" + str(budget - total) + " left.")
        else:
            print("  Within budget. $" + str(budget - total) + " left.")

    elif choice == "4":
        print("Goodbye,", name + "!")
        print("-" * 40)
        print("Made by:", name, "|  Installment 5")
        break

    else:
        print("  Please choose 1, 2, 3 or 4.")

<<<<<<< HEAD
    print()     
=======
    print()     
>>>>>>> f5cf70931497f6a29ecdb634ca3f0a7117478f44
