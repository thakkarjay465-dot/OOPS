class Phone: 
    def __init__(self):
        self._battery = 50

    @property
    def battery(self):
        return self._battery

phone = Phone()
print(phone.battery)