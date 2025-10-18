from bank_account import BankAccount
from data_saving import load_account, save_account


accounts_data=load_account()

def main():
    print("Welcome To Tuwaiq Bank 🏦")
    while True:
            # Get user input for new account
            name = input("Enter account holder name: ")
            balance_input = input("Enter initial balance (default 0): ").strip()
            initial_balance = float(balance_input) if balance_input else 0

            # Creating an account from the user
            try:
                account=BankAccount(name,initial_balance)
                print(f"\nAccount created successfully! ({account})")
                break
            except Exception as e:
                print(f"⚠️ Account Error: {e}")

    
    menu = '''\nChoose an action:
1. Deposit
2. Withdraw
3. Show balance
4. Exit'''

    while True:
        
        print(menu)

        choice = input("Enter choice (1-4): ")

        if choice == "1":
            amount = float(input("Enter amount to deposit: "))
            try:
                account.deposit(amount)
                print(f"New balance: {account.get_balance()} SAR")
            except Exception as e:
                print(f"⚠️ Deposit Error: {e}")


        elif choice == "2":
            amount = float(input("Enter amount to withdraw: "))
            try:
                account.withdraw(amount)
                print(f"New balance: {account.get_balance()} SAR")
            except Exception as e:
                print(f"⚠️ Withdrawal Error: {e}")

        elif choice == "3":
            print(f"Current balance: {account.get_balance()} SAR")
        
        elif choice == "4":
            print("💾 Saving account and exiting...")
            accounts_data.append(account.to_dict())
            save_account(accounts_data)
            print("Data saved successfully! Goodbye!👋 ")
            break
        else:
            print("Invalid choice, please try again.")


if __name__=="__main__":
    main()




    '''
    account1 = BankAccount("Ghala Alshammari", 1000)
    account2 = BankAccount("Sara Ahmed")
    

    print("Account Details")
    print(f"Account Holder: {account1.get_account_holder()}")
    print(f"Current Balance: {account1.get_balance()} SAR\n")
    print(f"Account Holder: {account2.get_account_holder()}")
    print(f"Current Balance: {account2.get_balance()} SAR\n")

    account2.deposit(500)
    account1.deposit(500)
    print(f"After Deposit in {account2.get_account_holder()} Account, Balance: {account2.get_balance()} SAR")
    print(f"After Deposit in {account1.get_account_holder()} Account, Balance: {account1.get_balance()} SAR\n")
    try:
        account1.withdraw(100)
        print(f"The Balance After Withdrawal in {account2.get_account_holder()} Account: {account2.get_balance()} SAR")
    except Exception as e:
        print(f"⚠️ Withdrawal Error: {e}")

    try:
        account2.withdraw(2000)
    except Exception as e:
        print(f"⚠️ Withdrawal Error: {e}\n")

    print(f"Final Balance in {account2.get_account_holder()} Account: {account2.get_balance()} SAR")
    print(f"Final Balance in {account1.get_account_holder()} Account: {account1.get_balance()} SAR")
    '''

