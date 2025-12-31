# EXPENSE TRACKER

expenses = []
print("Welcome to Expense Tracker")

while True:
    print("\n=== MENU ===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    # 1. ADD EXPENSE
    if choice == 1:
        Date = input("Enter the date: ")
        Category = input("Enter which type of expense it is: ")
        description = input("Enter more detail if you want: ")
        amount = float(input("Enter the expense amount: "))

        expense = {
            "date": Date,
            "category": Category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        print("Done bro, expense added successfully")

    # 2. VIEW ALL EXPENSES
    elif choice == 2:
        if len(expenses) == 0:
            print("No expense added")
        else:
            print("This is your expense list:")
            count = 1
            for eachkharcha in expenses:
                print(
                    f"Kharcha number {count} -> "
                    f"{eachkharcha['date']}, "
                    f"{eachkharcha['category']}, "
                    f"{eachkharcha['description']}, "
                    f"{eachkharcha['amount']}"
                )
                count += 1

    # 3. VIEW TOTAL EXPENSE
    elif choice == 3:
        total = 0
        for eachkharcha in expenses:
            total += eachkharcha["amount"]
        print("\nTotal kharcha =", total)

    # 4. EXIT
    elif choice == 4:
        print("Thank you for using the system 🙏")
        break

    # INVALID CHOICE
    else:
        print("INVALID CHOICE, PLEASE TRY AGAIN")




