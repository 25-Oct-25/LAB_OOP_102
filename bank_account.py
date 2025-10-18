
class BankAccount:
    def __init__(self,account_holder,initial_balance=0) -> None:
        if not isinstance(account_holder, str) or not account_holder.strip():
            raise ValueError("Account holder name must be a non-empty string.")
        if not isinstance(initial_balance, (int, float)) or initial_balance < 0:
            raise ValueError("Initial balance must be a non-negative number.")
        
        self.__account_holder = account_holder.strip().title()
        self.__initial_balance = float(initial_balance)


    def deposit(self, amount):
        if not isinstance(amount, (int, float)) or amount <= 0:  # Validate deposit amount
            raise ValueError("Deposit amount must be a positive number.")

        self.__initial_balance += amount
        return self.__initial_balance
    
    
    def withdraw(self, amount):
        if not isinstance(amount, (int, float)) or amount <= 0:   # Validate withdrawal amount
            raise ValueError("Withdrawal amount must be a positive number.")
        if amount > self.__initial_balance:  # Check for sufficient balance
            raise Exception("Insufficient funds.")
        
        self.__initial_balance -= amount
        return self.__initial_balance
    
    
    def get_balance(self):
        return self.__initial_balance
    
    
    def get_account_holder(self):
        return self.__account_holder
    

    def to_dict(self):
        """Convert account data into a dictionary for saving in JSON."""
        return {
            "account_holder":self.__account_holder,
            "initial_balance":self.__initial_balance
        }
    
    def __str__(self):
        return f"Account holder: {self.__account_holder} and Balance: {self.__initial_balance:.2f} SAR"