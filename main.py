from bank_account import BankAccount

account1 = BankAccount("RoRo", 100)
print(account1.get_account_holder())
print(account1.get_balance())
print(account1.deposit(50))

try:
    print(account1.withdraw(200))
except Exception as e:
    print(e)

print(account1.withdraw(100))
print(account1.get_balance())
