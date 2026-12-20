class Payment:

    def __init__(self, amount):
        self.__amount = amount

    def get_amount(self):
        return self.__amount

    def pay(self):
        raise NotImplementedError

class UPIPayment(Payment):

    def pay(self):
        print(
            "UPI payment successful: Rs.",
            round(self.get_amount(), 2)
        )

class CardPayment(Payment):

    def pay(self):
        print(
            "Card payment successful: Rs.",
            round(self.get_amount(), 2)
        )

class CashOnDelivery(Payment):

    def pay(self):
        print(
            "Pay Rs.",
            round(self.get_amount(), 2),
            "during delivery"
        )
