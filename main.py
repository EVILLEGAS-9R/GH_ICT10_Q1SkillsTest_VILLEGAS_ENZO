from pyscript import display, document

# product prices (from your SW2)
menu_prices = {
    "Nan Tea": 85.00,
    "Caramel Macchiato": 99.99,
    "Red Velvet Cake": 350.00,
    "Iced Tea": 70.00,
    "Sparkling Water": 40.00
}

def create_order(e):
    name = document.getElementById("cust_name").value
    address = document.getElementById("cust_address").value
    contact = document.getElementById("cust_contact").value

    selected_items = []
    total = 0

    if document.getElementById("nan_tea").checked:
        selected_items.append("Nan Tea")
        total += menu_prices["Nan Tea"]

    if document.getElementById("caramel_macchiato").checked:
        selected_items.append("Caramel Macchiato")
        total += menu_prices["Caramel Macchiato"]

    if document.getElementById("red_velvet_cake").checked:
        selected_items.append("Red Velvet Cake")
        total += menu_prices["Red Velvet Cake"]

    if document.getElementById("iced_tea").checked:
        selected_items.append("Iced Tea")
        total += menu_prices["Iced Tea"]

    if document.getElementById("sparkling_water").checked:
        selected_items.append("Sparkling Water")
        total += menu_prices["Sparkling Water"]

    document.getElementById("output").innerHTML = ""

    order_summary = f"""
    Order Summary
    
    Name: {name}
    Address: {address}
    Contact: {contact}

    Items Ordered: {', '.join(selected_items) if selected_items else 'No items selected'}

    Total Amount: ₱{total:.2f}
    """

    display(order_summary, target="output")
