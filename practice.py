# class Student: 
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks 

#     def Set_marks(self, marks):
#         if marks < 0 or marks > 100:
#             raise ValueError("marks must be between 0 to 100!")
#         self.marks = marks

#     def result(self):
#         if self.marks >= 35:
#             return "Pass"
#         else:
#             return "Fail"

# jay = Student("jay", 80)
# rohit = Student("rohit", 900)

# jay.Set_marks(80)
# print(jay.result())


# rohit.Set_marks(90)
# print(rohit.result())


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.set_balance(balance)

    def set_balance(self, balance):
        if balance < 0:
            raise ValueError("Balance is negative")
        self.balance = balance

    def show_balance(self):
        return self.balance

jay = BankAccount("jay", 500)
# amit = Bank   Account("amit", -500)

print(jay.show_balance())
# print(amit.show_balance())

try: 
    BankAccount("amit", -500)
except ValueError as e: 
    print(e)

jay.balance = -1000
print(jay.show_balance())