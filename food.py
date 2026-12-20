# Tuple - Restaurant locations
locations = ("Chennai", "Velachery", "Salem")

# Set - Unique food categories
categories = {"Veg", "Non-Veg", "Snacks", "Drinks"}

# Dictionary - Food menu
food_menu = {
    1: {"name": "Chicken Biryani", "price": 180,
        "available": True},

    2: {"name": "Veg Biryani", "price": 120,
        "available": True},

    3: {"name": "Pizza", "price": 250,
        "available": True},

    4: {"name": "Burger", "price": 100,
        "available": True},

    5: {"name": "Dosa", "price": 60,
        "available": False},

    6: {"name": "Fresh Juice", "price": 50,
        "available": True}
}

def display_menu():

    print("\n--- Swiggy Food Menu ---")

    for number, food in food_menu.items():

        if food["available"]:
            status = "Available"
        else:
            status = "Not Available"

        print(
            number,
            food["name"],
            "- Rs.", food["price"],
            "-", status
        )

def add_to_cart(cart, food_number, quantity):

    if food_number not in food_menu:
        print("Invalid food number")

    elif not food_menu[food_number]["available"]:
        print("Food is currently unavailable")

    elif quantity <= 0:
        print("Enter a valid quantity")

    else:

        food = food_menu[food_number]

        order = {
            "name": food["name"],
            "price": food["price"],
            "quantity": quantity,
            "total": food["price"] * quantity
        }

        cart.append(order)

        print(food["name"], "added to cart")

def calculate_bill(cart):

    subtotal = 0

    print("\n--- Order Summary ---")

    for item in cart:

        print(
            item["name"],
            "x", item["quantity"],
            "= Rs.", item["total"]
        )

        subtotal += item["total"]

    # Free delivery for orders above Rs. 500
    if subtotal > 500:
        delivery_charge = 0
    else:
        delivery_charge = 40

    gst = subtotal * 5 / 100

    total = subtotal + gst + delivery_charge

    print("Subtotal       : Rs.", subtotal)
    print("GST (5%)       : Rs.", round(gst, 2))
    print("Delivery charge: Rs.", delivery_charge)
    print("Total bill     : Rs.", round(total, 2))

    return total
