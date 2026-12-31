class Bankaccount:
    def __init__(self, owner, balance):
        self.balance = balance 
        self.owner = owner

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value): 
        if value < 0:
            raise ValueError("Balance cant be negative")
        self.balance = value


jay = Bankaccount("jay", 500)
jay.balance = 200 
print(jay.balance())

try:
    jay.balance = -1000
except ValueError as e:
    print(e)

