from Order import orders


def calculate_total():
    total = 0
    for order in orders:
        total += order["price"] * order["quantity"]
    return total


def calculate_discount(total):
    if total > 1000000:
        return total * 0.10
    return 0


def print_invoice():
    if len(orders) == 0:
        print("No orders have been placed yet.")
        return

    total = calculate_total()
    discount = calculate_discount(total)
    final_amount = total - discount

    print("\n========== Invoice ==========")
    for order in orders:
        print(f"{order['name']} x {order['quantity']}")
    print("-----------------------------")
    print(f"Total: {total} Toman")
    print(f"Discount: {discount} Toman")
    print(f"Final amount: {final_amount} Toman")
    print("=============================")
