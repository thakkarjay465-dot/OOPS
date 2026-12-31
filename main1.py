class Student: 
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def check_performance(self):
        if self.marks >= 35:
            return "Pass"
        else: 
            return "Fail"

    def update_marks(self, up_marks):
         self.marks = up_marks


jay = Student("jay", 1, 20)
print(jay.check_performance())
jay.update_marks(70)

amit = Student("amit", 2, 40)
amit.update_marks(50)
print(amit.check_performance())
# print(jay)
print(jay.check_performance())