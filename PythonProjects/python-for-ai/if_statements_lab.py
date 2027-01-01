# part-1

age=int(input("Enter your age: "))
if age>=18:
    print("Adult user")

print("Part -2")

temprature=int(input("Enter temperature: "))
if temprature>30:
    print("Hot day")
else:
    print("Nice weather!")

print("Part -3")
score = int(input("Enter score: "))
if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - You can do better!")
else:
    print("F - Need improvement")


print("Part -4")

age = int(input("Enter your age: "))
has_license = True
weekend = False
holiday = True
raining = False
print(age >= 18 and has_license)
print(weekend or holiday)
print(not raining)


print("Part -5")

has_ticket = True
age = int(input("Enter your age: "))
if has_ticket:
    if age >= 18:
        print("Enjoy the movie!")
    else:
        print("Need adult supervision")
else:
    print("Buy a ticket first")


print("Part -6")
# part-6a
# if x > 5
#     print("Big") #Missing colon after if statement, should be if x > 5:
# Corrected code:
x = 10
if x > 5:
    print("Big")

# part-6b
# if x = 5:
#     print("Five") #Incorrect assignment operator used in if statement, should be comparison operator '=='
# Corrected code:
x = 5
if x == 5:
    print("Five")

# part-6c
# if True:
#     print("Hello") # IndentationError, print statement should be indented under if statement
# Corrected code:
if True:
    print("Hello")
