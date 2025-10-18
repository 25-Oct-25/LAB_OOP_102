# bank_account.py

from account import Account

class BankAccount(Account):

    def __init__(self, account_holder: str, initial_balance: float = 0.0):
        super().__init__(account_holder, initial_balance)

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        return self._balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance:
            raise Exception("Insufficient funds.")
        self._balance -= amount
        return self._balance
