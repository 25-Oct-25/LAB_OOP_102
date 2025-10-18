#Simple bank account class.

class BankAccount:
    """Represents a simple bank account with basic operations."""

    def __init__(self, account_holder, initial_balance=0):
        """Initialize a new bank account.

        Args:
            account_holder (str): The account holder's name (non-empty).
            initial_balance (int|float, optional): Starting balance. Defaults to 0.

        Raises:
            ValueError: If account_holder is empty.
            ValueError: If initial_balance is negative.
        """
        if not account_holder:
            raise ValueError("account_holder is required")
        if initial_balance < 0:
            raise ValueError("initial_balance cannot be negative")
        self._holder = account_holder
        self._balance = float(initial_balance)

    def deposit(self, amount):
        """Deposit a positive amount into the account.

        Args:
            amount (int|float): Amount to deposit (must be > 0).

        Returns:
            float: Updated balance after the deposit.

        Raises:
            ValueError: If amount is not greater than zero.
        """
        if amount <= 0:
            raise ValueError("deposit amount must be > 0")
        self._balance += amount
        return self._balance

    def withdraw(self, amount):
        """Withdraw an amount if there are sufficient funds.

        Args:
            amount (int|float): Amount to withdraw (must be > 0).

        Returns:
            float: Updated balance after the withdrawal.

        Raises:
            ValueError: If amount is not greater than zero.
            Exception: If amount is greater than the available balance.
        """
        if amount <= 0:
            raise ValueError("withdraw amount must be > 0")
        if amount > self._balance:
            # don't change balance; not enough funds
            raise Exception("Insufficient funds")
        self._balance -= amount
        return self._balance

    def get_balance(self):
        """Get the current account balance.

        Returns:
            float: Current balance.
        """
        return self._balance

    def get_account_holder(self):
        """Get the account holder's name.

        Returns:
            str: Account holder name.
        """
        return self._holder
