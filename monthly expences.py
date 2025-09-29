from functools import reduce

def main():
    expenses = []
    print("Enter your monthly expenses. Type 'done' when finished.")

    while True:
        exp_type = input("Expense name (or 'done'): ")
        if exp_type.lower() == "done":
            break
        try:
            amount = float(input(f"Amount for {exp_type}: "))
            expenses.append((exp_type, amount))
        except ValueError:
            print("Enter a number for the amount.")

    if not expenses:
        print("No expenses entered.")
        return

    # total
    total = reduce(lambda x, y: x + y[1], expenses, 0)

    # highest
    highest = reduce(lambda a, b: a if a[1] > b[1] else b, expenses)

    # lowest
    lowest = reduce(lambda a, b: a if a[1] < b[1] else b, expenses)

    print("\n--- Report ---")
    print(f"Total: ${total:.2f}")
    print(f"Highest: {highest[0]} - ${highest[1]:.2f}")
    print(f"Lowest: {lowest[0]} - ${lowest[1]:.2f}")

if __name__ == "__main__":
    main()
