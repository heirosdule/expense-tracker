# Project: Expense Tracker - Installment 4
# Author: Heirosdule Nadala
# Expense tracker that does math (subtotal, tax, budget)

print("=" * 40)
print(" " * 10 + "EXPENSE TRACKER")
print(" " * 5 + "Know where your money goes.")
print("=" * 40)

print()
print("MAIN MENU")
print("  [1] Add an expense" + " " * 12 + "(coming soon)")
print("  [2] View all expenses" + " " * 9 + "(coming soon)")
print("  [3] Show total spent" + " " * 10 + "(coming soon)")
print("  [4] Exit" + " " * 22 + "(coming soon)")
print()

name = input("What's your name? ")
print("Welcome,", name + "! Let's log two expenses.")

subtotal = 0


item1 = input("First expense? ")
amount1 = float(input("Amount? "))


if amount1 > 200:
    print("  Huge expense - are you sure?")
elif amount1 > 100:
    print("  Big expense.")
elif amount1 > 50:
    print("  Moderate expense.")
else:
    print("  Small expense.")

subtotal = subtotal + amount1


item2 = input("Second expense? ")
amount2 = float(input("Amount? "))


if amount2 > 200:
    print("  Huge expense - are you sure?")
elif amount2 > 100:
    print("  Big expense.")
elif amount2 > 50:
    print("  Moderate expense.")
else:
    print("  Small expense.")

subtotal = subtotal + amount2


if amount1 > 100 and amount2 > 100:
    print("  Two big expenses in a row - slow down!")

average = subtotal / 2

tax_percent = float(input("Tax rate %? "))
tax = subtotal * (tax_percent / 100)
total = subtotal + tax

budget = float(input("Your budget? "))
over_budget = total > budget
left = budget - total


print()
print("-" * 40)
print("SUMMARY")
print("  -", item1 + ":\t$" + str(amount1))
print("  -", item2 + ":\t$" + str(amount2))
print("Subtotal:\t$" + str(subtotal))
print("Average:\t$" + str(average))
print("Tax (" + str(tax_percent) + "%):\t$" + str(tax))
print("Grand total:\t$" + str(total))


if total > budget:
    print("Over budget by $" + str(total - budget) + "!")
elif total > budget * 0.9:
    print("Careful: only $" + str(budget - total) + " left.")
else:
    print("Within budget. $" + str(budget - total) + " left.")

print("-" * 40)
print("Made by:", Heirosdule Nadala, "|  Installment 4")
