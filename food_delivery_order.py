class Order:
    def __init__(self):
        self._status = "placed"

    @property
    def status(self):
        return self._status

    def pay(self):
        if self._status != "placed":
            raise ValueError("You can't pay now")
        self._status = "paid"

    def deliver(self):
        if self._status != "paid":
            raise ValueError("you haven't paid for the order pay first")
        self._status = "delivered"

order = Order()
order.pay()
order.deliver()
order.status = "free pizza"
print(order.status)