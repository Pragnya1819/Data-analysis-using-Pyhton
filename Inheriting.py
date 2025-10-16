class InsuffError(Exception):
    """Raised when a transaction exceeds the account balance"""
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsuffError("Withdrawal amount exceeds available balance")
    return balance - amount

try:
    account_balance = 350
    account_balance = withdraw(account_balance, 150)
    print("Remaining Balance:", account_balance)
except InsuffError as e:
    print(f"Error: {e}")
