# test_bank_account.py

from bank_account import BankAccount, InsufficientFundsError

def main():
    # Create a bank account for John Doe with an initial balance of 100.0
    account = BankAccount("John Doe", 100.0)

    print(f"Account Holder: {account.get_account_holder()}")
    print(f"Initial Balance: {account.get_balance()}")

    # Test depositing money
    try:
        new_balance = account.deposit(50.0)
        print(f"Deposited 50.0, New Balance: {new_balance}")
    except ValueError as e:
        print(e)

    # Test withdrawing money
    try:
        new_balance = account.withdraw(30.0)
        print(f"Withdrew 30.0, New Balance: {new_balance}")
    except InsufficientFundsError as e:
        print(e)
    except ValueError as e:
        print(e)

    # Test withdrawing more than the balance
    try:
        account.withdraw(150.0)
    except InsufficientFundsError as e:
        print(e)

    # Final balance
    print(f"Final Balance: {account.get_balance()}")


main()