product = input("Enter product name: ")
unit_price = float(input("Enter unit price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount: "))
subtotal = unit_price * quantity
payable = subtotal - discount
print(f"Product: {product}")
print(f"Subtotal: {subtotal}")
print(f"Payable: {payable}")