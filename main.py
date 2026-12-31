# class Car: 
#     def __init__(self, color):
#         self.color = color

#     def paint(self, new_color):
#         self.color = new_color

# car1 = Car("red")
# print(car1.color)

# car2 = Car("black")
# print(car2.color)

# car1.paint("blue")
# car2.paint("green")
# print(car1.color)
# print(car2.color)

class Phone: 
    def __init__(self, battery):
        self.battery = battery 
        # return self.battery

    def charge(self):
        self.battery = 100
        return self.battery

phone1 = Phone(20)
print(phone1.battery)
print(phone1.charge())