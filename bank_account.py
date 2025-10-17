class BankAccount:
    
    def __init__ (self, account_holder, initial_balance =0):
        self.__account_holder = account_holder
        self.__balance = initial_balance
    
    def deposit (self, amount):
        if amount<=0:
            raise Exception("Amount should be greater than 0")
        self.__balance+= amount
        return self.__balance
    
    def withdraw (self, amount):
        if amount<=0:
            raise Exception("Withdraw amount should be greater than 0")
        if self.__balance<amount:
            raise Exception("Insufficient funds")
        
        self.__balance -= amount
        return self.__balance
    
    def get_balance(self):
        return self.__balance
    def get_account_holder(self):
        return self.__account_holder
    