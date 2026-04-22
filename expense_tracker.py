import csv
from datetime import datetime

FILENAME = "expenses.csv"

def initialize_file():
    try:
        with open(FILENAME, 'x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])
    except FileExistsError:
        pass

def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Enter category (Food, Travel, etc): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open(FILENAME, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("✅ Expense added successfully!\n")

# View all expenses
def view_expenses():
    try:
        with open(FILENAME, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("No expenses found.\n")

def total_expense():
    total = 0
    try:
        with open(FILENAME, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # skip header
            for row in reader:
                total += float(row[2])
        print(f"💰 Total Expense: ₹{total}\n")
    except FileNotFoundError:
        print("No data available.\n")

def main():
    initialize_file()

    while True:
        print("====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Expense")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            total_expense()
        elif choice == '4':
            print("Exiting... 👋")
            break
        else:
            print("Invalid choice!\n")

if __name__ == "__main__":
    main()