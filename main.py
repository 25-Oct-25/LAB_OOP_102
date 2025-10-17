from bank_account import BankAccount

acc = BankAccount("Nawaf", 100)

##negative deposit
try:
    acc.deposit(-50)
except Exception as e:
    print("Deposit error:", e)

##no enough balance
try:
    acc.withdraw(500)
except Exception as e:
    print("Withdraw error:", e)

##negative withdraw
try:
    acc.withdraw(-20)
except Exception as e:
    print("Withdraw error:", e)

##no deposit error
try:
    print(acc.deposit(100))

except Exception as e:
    print("Deposit error: ",e )

##no withdraw error
try:
    print(acc.withdraw(50))
except Exception as e:
    print("withdraw error: ",e)