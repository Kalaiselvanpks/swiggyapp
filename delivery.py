class Delivery:

    def __init__(self, customer_name):
        self.customer_name = customer_name

    def order_confirmed(self):
        print("Order confirmed for", self.customer_name)

class FoodDelivery(Delivery):

    def __init__(self, customer_name):
        super().__init__(customer_name)

    def start_delivery(self):

        print("Restaurant is preparing your food")
        print("Delivery partner assigned")
        print("Your food is on the way")
        print("Estimated delivery time: 30 minutes")
