menu = {
    "Dosa": 80,
    "Idli": 40,
    "Thali": 150,
    "Tea": 20}

order = []

def add_item():
    item = input("Order item: ").title()
    if item not in menu:
        print("Item not on the menu. Available: Dosa, Idli, Thali, Tea")
        return
    try:
        quantity = int(input("Quantity: "))
    except ValueError:
        print("Invalid quantity. Enter a whole number.")
        return
    if quantity < 1:
        print("Quantity must be at least 1.")
        return
    order.append([item, quantity])
    print(f"{item} x{quantity} added | Amount: {menu[item] * quantity}")

def calculate_subtotal():
    subtotal = 0
    for item, quantity in order:
        subtotal = subtotal + menu[item] * quantity
    return subtotal

def calculate_discount(subtotal):
    if subtotal > 500:
        return subtotal * 10 / 100
    return 0

def calculate_gst(amount):
    return amount * 5 / 100

def calculate_total(amount, gst):
    return amount + gst

def generate_bill():
    if not order:
        print("No items ordered")
        return
    subtotal = calculate_subtotal()
    discount = calculate_discount(subtotal)
    amount = subtotal - discount
    gst = calculate_gst(amount)
    total = calculate_total(amount, gst)

    items = []
    for item, quantity in order:
        items.append(f"{item} x{quantity} = {menu[item] * quantity}")

    print("\n------ Restaurant Bill ------")
    if len(order) > 1:
        print(" | ".join(items))
    if discount > 0:
        print(f"Subtotal: {subtotal} | Discount (10%): {discount:.2f}")
        print(f"GST (5%): {gst:.2f}")
        print(f"Grand Total: {total:.2f}")
    else:
        print(f"Subtotal: {subtotal} | Discount: {discount:.2f}")
        print(f"GST (5%): {gst:.2f} | Grand Total: {total:.2f}")
    order.clear()

while True:
    print("\n1. Show Menu")
    print("2. Order Item")
    print("3. Generate Bill")
    print("4. Exit")
    choice = input("Enter Choice: ")
    if choice == "1":
        print(menu)
    elif choice == "2":
        add_item()
    elif choice == "3":
        generate_bill()
    elif choice == "4":
        break
    else:
        print("Invalid choice")