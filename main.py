from pyscript import Element

# Define food items and their prices
FOOD_MENU = {
    "Burger": 150,
    "Pizza": 250,
    "Pasta": 200,
    "Salad": 120
}

def calculate_order(event=None):
    """
    Collect customer info, calculate total, and display summary.
    """
    # Collect customer information
    name = Element("name").value.strip()
    address = Element("address").value.strip()
    contact = Element("contact").value.strip()

    if not name or not address or not contact:
        Element("summary-text").write("Please fill in all customer information fields.")
        return

    # Collect selected food items
    selected_food = []
    total = 0
    for food, price in FOOD_MENU.items():
        checkbox = Element(food.lower())
        if checkbox.element.checked:
            selected_food.append(f"{food} - ₱{price}")
            total += price

    if not selected_food:
        Element("summary-text").write("Please select at least one food item.")
        return

    # Creates the order summary
    summary = f"""
    <b>Customer Name:</b> {name}<br>
    <b>Address:</b> {address}<br>
    <b>Contact:</b> {contact}<br><br>
    <b>Ordered Items:</b><br>
    {"<br>".join(selected_food)}<br><br>
    <b>Total Amount:</b> ₱{total}
    """
    Element("summary-text").write(summary)

# Bind the button to the calculate_order function
Element("submit-order").element.onclick = calculate_order
