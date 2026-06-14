import csv

FILE_NAME = "expenses.csv"

def add_expense():
    date = input("enter date (DD-MM-YYYY): ")
    category = input("enter category: ")
    amount = float(input("enter amount: "))
    description = input("enter description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense added successfully....")

def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            print("\n--- All expenses ---")
            for row in reader:
                print("{:<15} {:<15} {:<10} {:<20}".format(*row))

    except FileNotFoundError:
        print("No expenses found....")

def search_by_category():
    category = input("Enter category to search: ")

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        print("\nMatching expenses:")
        for row in reader:
            if row[1].lower() == category.lower():
                print(row)
                found = True

    if not found:
        print("No expenses found in this category....")

def total_per_category():
    totals = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            category = row[1]
            amount = float(row[2])

            if category in totals:
                totals[category] += amount
            else:
                totals[category] = amount

    print("\n--- total spending per category ---")
    for category, total in totals.items():
        print(category, ":", total)

def monthly_spending():
    month = input("Enter month and year (MM-YYYY): ")

    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            date = row[0]

            if date[3:] == month:
                total += float(row[2])

    print(f"Total spending for {month}: ₹{total}")

def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Search by category")
        print("4. Total per category")
        print("5. Monthly spending")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_by_category()

        elif choice == "4":
            total_per_category()

        elif choice == "5":
            monthly_spending()

        elif choice == "6":
            print("Thank you for using Expense Tracker.....")
            break

        else:
            print("Invalid choice!")

main()
