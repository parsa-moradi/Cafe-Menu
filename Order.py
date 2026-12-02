from Menu import menu

orders = []


def add_order():
    name = input("Product name: ").strip().lower()

    if name not in menu:
        print("Sorry, this product is not on the menu.")
        return

    quantity = input("Quantity: ").strip()

    if not quantity.isdigit() or int(quantity) <= 0:
        print("Invalid quantity. Please enter a positive number.")
        return

    order = {
        "name": name,
        "price": menu[name],
        "quantity": int(quantity)
    }
    orders.append(order)
    print("Order added successfully.")


def show_orders():
    if len(orders) == 0:
        print("No orders have been placed yet.")
        return

    print("\n----- Orders -----")
    for order in orders:
        print(f"{order['name']} | price: {order['price']} | quantity: {order['quantity']}")
