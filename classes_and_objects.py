class BankAccount:
    def __init__(self, balance, owner):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount

asha = BankAccount(500, "asha")
ravi = BankAccount(400, "ravi")

