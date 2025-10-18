import bank_account

def main():
    try:
      
        account = bank_account.BankAccount("Brouq Saeed", 500)

        print(f"Account Holder: {account.get_account_holder()}")
        print(f"Initial Balance: {account.get_balance()}")

       
        account.deposit(200)
        print(f"After Deposit: {account.get_balance()}")

      
        account.withdraw(300)
        print(f"After Withdraw: {account.get_balance()}")

      
        try:
            account.withdraw(1000)
        except Exception as e:
            print(f"Error: {e}")

        print(f"Final Balance: {account.get_balance()}")

    except Exception as e:
        print(f"Account error: {e}")

if __name__ == "__main__":
    main()

