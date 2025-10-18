from bank_account import SavingsAccount

name = input("Enter account holder name: ")

try:
    initial_balance = float(input("Enter initial balance (or press Enter for 0): ") or 0)
    account = SavingsAccount(name, initial_balance)
except ValueError as e:
    print("Error:", e)
    exit()

print("\n--- Savings Account Created Successfully ---")
print("Account Holder:", account.get_account_holder())
print("Current Balance:", account.get_balance())

while True:
    print("\nChoose an option:")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Add Interest")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        try:
            amount = float(input("Enter amount to deposit: "))
            new_balance = account.deposit(amount)
            print("Deposit successful. New balance:", new_balance)
        except ValueError as e:
            print("Error:", e)

    elif choice == "2":
        try:
            amount = float(input("Enter amount to withdraw: "))
            new_balance = account.withdraw(amount)
            print("Withdrawal successful. New balance:", new_balance)
        except Exception as e:
            print("Error:", e)

    elif choice == "3":
        print("Current balance:", account.get_balance())

    elif choice == "4":
        new_balance = account.add_interest()
        print("Interest added. New balance:", new_balance)

    elif choice == "5":
        print("Thank you for using our bank system!")
        break

    else:
        print("Invalid choice. Please try again.")
