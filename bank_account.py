class Bankaccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid value")
        self._balance += amount
        return self._balance

    def withdraw(self, amount):
        if amount <= 0 or amount > self._balance:
            raise ValueError("Invalid amount")
        self._balance -= amount
        return self._balance

jay = Bankaccount("jay", 1000)
rohan = Bankaccount("rohan", 500)

# print(jay.deposit(500))
# # print(jay.deposit(-5000))
# print(rohan.withdraw(500))

# try:
#     jay.deposit(-5000)
# except ValueError as e:
#     print(e)

# try:
#     jay.withdraw(0)
# except ValueError as e:
#     print(e)

# print(jay.balance)

jay.balance = -999999
print(jay.balance)
print(jay._balance)
print(jay.deposit(500))