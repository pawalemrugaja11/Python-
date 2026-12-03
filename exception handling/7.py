class InsufficientBalance(Exception):
    pass


balance = 5000
withdraw = 7000

try:
    if withdraw > balance:
        raise InsufficientBalance("Insufficient account balance")

    balance = balance - withdraw
    print("Remaining Balance:", balance)

except InsufficientBalance as e:
    print("Error:", e)
