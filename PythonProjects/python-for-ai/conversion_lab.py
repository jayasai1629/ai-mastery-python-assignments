print("Part-1")
quantity = "4"
price = "25.5"
customer_id = 102
print("Original types:")
print(f"quantity: {type(quantity)}")
print(f"price: {type(price)}")
print(f"customer_id: {type(customer_id)}")

quantity = int(quantity)
price = float(price)
customer_id = str(customer_id)

total = quantity * price
print(f"\nConverted types:")
print(f"quantity: {type(quantity)}")
print(f"price: {type(price)}")
print(f"customer_id: {type(customer_id)}")
print(f"Total: {total}")

# Multiplying the original strings will not work because strings cannot be directly multiplied in Python. You need to convert them to numeric types first.

print("\n")
print("Part-2")

print(f"5 + 2.5 = {5 + 2.5} (type: {type(5 + 2.5)})")
print(f"int('25') + 5 = {int('25') + 5} (type: {type(int('25') + 5)})")
print(f"float('12.5') = {float('12.5')} (type: {type(float('12.5'))})")
print(f"int(12.5) = {int(12.5)} (type: {type(int(12.5))}")
print(f"str(25) = {str(25)} (type: {type(str(25))}")

# Explanation:
# Converting 12.5 to int loses its fractional part because the int() function removes the decimal portion, keeping only the integer part.
# The expression 5 + 2.5 results in a float because one of the operands (2.5) is a float.

print("\n")
print("Part-3")

print(bool(0))      # False, zero empty laga
print(bool(1))      # True
print(bool(""))     # False, empty string
print(bool("False")) # True, text undi kabati, meaning chudodu

print("\n")
print("Part-4")

# print(int("hello"))  # ValueError, letters number kadu
# print(int("12.5"))   # ValueError, float string cannot be converted to int directly
print(int("25"))
print(float("12.5"))

