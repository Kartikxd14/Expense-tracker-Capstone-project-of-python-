# ==========================================
#       PERSONAL EXPENSE TRACKER
# ==========================================

expenses = []


# ---------- ADD EXPENSE ----------
def add_expense():
    print("\n--- Add New Expense ---")

    category = input("Enter expense category: ").strip().title()
    description = input("Enter expense description: ").strip()

    if not category or not description:
        print("Category and description cannot be empty!")
        return

    try:
        amount = float(input("Enter expense amount (Rs.): "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        expense = {
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        print("Expense added successfully!")

    except ValueError:
        print("Invalid amount! Please enter a number.")


def view_expenses():
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    print("-" * 65)
    print(f"{'No.':<5}{'Category':<18}{'Description':<25}{'Amount (Rs.)':>15}")
    print("-" * 65)

    for i, expense in enumerate(expenses, start=1):
        print(
            f"{i:<5}"
            f"{expense['category']:<18}"
            f"{expense['description']:<25}"
            f"{expense['amount']:>15.2f}"
        )

    print("-" * 65)


def total_expenses():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"\nTotal Expenses: Rs. {total:.2f}")


def category_summary():
    print("\n--- Category-wise Expense Summary ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    for category, amount in category_totals.items():
        print(f"{category:<20} Rs. {amount:.2f}")


def delete_expense():
    view_expenses()

    if not expenses:
        return

    try:
        number = int(input("\nEnter expense number to delete: "))

        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            print(f"Deleted: {removed['description']} - Rs. {removed['amount']:.2f}")
        else:
            print("Invalid expense number!")

    except ValueError:
        print("Please enter a valid integer!")


def main():
    while True:
        print("\n========================================")
        print("       PERSONAL EXPENSE TRACKER")
        print("========================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Total Expenses")
        print("4. Category-wise Summary")
        print("5. Delete Expense")
        print("6. Exit")
        print("========================================")

        try:
            choice = int(input("Enter your choice (1-6): "))

            if choice == 1:
                add_expense()

            elif choice == 2:
                view_expenses()

            elif choice == 3:
                total_expenses()

            elif choice == 4:
                category_summary()

            elif choice == 5:
                delete_expense()

            elif choice == 6:
                print("Thank you for using Personal Expense Tracker!")
                break

            else:
                print("Invalid choice! Please select between 1 and 6.")

        except ValueError:
            print("Invalid input! Please enter a number.")


main()