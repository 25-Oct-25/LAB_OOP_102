# main.py

from bank_account import BankAccount

def main():
    try:
        account = BankAccount("Rakan Saleh", 1000)
        print(f"Account holder: {account.get_account_holder()}")
        print(f"Initial balance: {account.get_balance()}")

        account.deposit(500)
        print(f"After deposit: {account.get_balance()}")

        account.withdraw(200)
        print(f"After withdrawal: {account.get_balance()}")

        try:
            account.withdraw(1000)
        except Exception as e:
            print("Error:", e)

        print("Final balance:", account.get_balance())

    except ValueError as ve:
        print("Input Error:", ve)

if __name__ == "__main__":
    main()
