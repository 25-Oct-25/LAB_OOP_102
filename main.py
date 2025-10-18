from bank_account import BankAccount

if __name__ == "__main__":
    acc = BankAccount("Yousef", 100)

    print("Holder:", acc.get_account_holder())
    print("Balance:", acc.get_balance())

    print("After deposit 50 ->", acc.deposit(50))
    print("After withdraw 30 ->", acc.withdraw(30))

    try:
        acc.withdraw(1000)  # will raise: insufficient funds
    except Exception as e:
        print("Withdraw failed:", e)

    print("Final balance:", acc.get_balance())
