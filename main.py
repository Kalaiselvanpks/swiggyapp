from customer import Customer

from food import display_menu, add_to_cart, calculate_bill

from payment import UPIPayment, CardPayment, CashOnDelivery

from delivery import FoodDelivery

def place_order():

    print("=" * 40)
    print("       WELCOME TO SWIGGY")
    print("=" * 40)

    name = input("Enter your name: ").strip()
    mobile = input("Enter mobile number: ").strip()

    if not name:
        print("Name cannot be empty")
        return

    if not mobile.isdigit() or len(mobile) != 10:
        print("Invalid mobile number")
        return

    # Create customer object
    customer = Customer(name, mobile)

    customer.display_profile()

    # Empty list for storing orders
    cart = []

    display_menu()

    while True:

        try:

            food_number = int(
                input("\nSelect food number (0 to finish): ")
            )

            if food_number == 0:
                break

            quantity = int(input("Enter quantity: "))

            add_to_cart(cart, food_number, quantity)

        except ValueError:
            print("Please enter a valid number")

    if not cart:
        print("Your cart is empty")
        return

    # Calculate total bill
    total = calculate_bill(cart)

    # Payment options
    print("\n--- Payment Options ---")
    print("1. UPI")
    print("2. Card")
    print("3. Cash on Delivery")

    while True:

        choice = input("Select payment option: ")

        if choice == "1":
            payment = UPIPayment(total)
            break

        elif choice == "2":
            payment = CardPayment(total)
            break

        elif choice == "3":
            payment = CashOnDelivery(total)
            break

        else:
            print("Invalid payment option")

    # Polymorphism
    payment.pay()

    # Inheritance
    delivery = FoodDelivery(customer.name)

    print("\n--- Order Status ---")

    delivery.order_confirmed()
    delivery.start_delivery()

    print("\nThank you for ordering from Swiggy!")

if __name__ == "__main__":
    place_order()
