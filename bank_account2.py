class Bankaccount: 
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("opening balance can't be negative")
        self.owner = owner 
        self._balance = balance
    
    @property
    def balance(self):
        return self._balance

    def deposit(self, amount): 
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self._balance:
            raise ValueError("not enough money")
        self._balance -= amount

asha = Bankaccount("asha", 1000)
asha.deposit(500)
asha.withdraw(200)
print(asha.balance)

try: 
    asha.withdraw(5000)
except ValueError as e:
    print(e)

try:
    asha.withdraw(-5000)
except ValueError as e:
    print(e)

asha.balance = 9999