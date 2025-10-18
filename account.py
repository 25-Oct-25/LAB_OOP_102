# account.py

class Account:

    def __init__(self, account_holder: str, initial_balance: float = 0.0):
        if not isinstance(account_holder, str) or not account_holder.strip():
            raise ValueError("Account holder name must be a non-empty string.")
        if not isinstance(initial_balance, (int, float)) or initial_balance < 0:
            raise ValueError("Initial balance must be a non-negative number.")

        self._account_holder = account_holder.strip()
        self._balance = float(initial_balance)

    def get_account_holder(self) -> str:
        return self._account_holder

    def get_balance(self) -> float:
        return self._balance
