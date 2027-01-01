first_name = "Anu"
last_name = "Rao"
course = "Python for AI"
print(first_name + " " + last_name, len(first_name + " " + last_name))

print("Name:", first_name + " " + last_name)
print("Course:", course)
print("=" * 20)
print(type(first_name == "Anu"))

print("\n")
print("Part-1b")

course_fee = 12000
discount_percent = 10
tax_percent = 18
discount_amount = course_fee * discount_percent / 100
price_after_discount = course_fee - discount_amount
tax_amount = price_after_discount * tax_percent / 100
final_price = price_after_discount + tax_amount
print("Course Fee:", course_fee)
print("Discount Amount:", discount_amount)
print("Price After Discount:", price_after_discount)
print("Tax Amount:", tax_amount)
print("Final Price:", final_price)

print(2 + 3 * 4)  # Multiplication first
print((2 + 3) * 4)  # Brackets first

print("\n")
print("Part-2")

students = 23
team_size = 5
print("students / team_size:", students / team_size) #students / team_size represents the division 
print("students // team_size:", students // team_size) #students // team_size represents the floor division
print("students % team_size:", students % team_size) #students % team_size represents the modulus operation which gives the remainder of the division

print("\n")
print("Part-3")

age = 21
score = 78
print("age == 21:", age == 21)
print("age != 18:", age != 18)
print("age > 18:", age > 18)
print("score >= 75:", score >= 75)
print("score < 90:", score < 90)
print("score <= 78:", score <= 78)
# age = 21 assigns value
# age == 21 compares value


print("\n")
print("Part-4")

has_completed_basics = True
has_submitted_assignment = True
is_banned = False
eligible_for_next_topic = has_completed_basics and has_submitted_assignment
needs_attention = not has_submitted_assignment or score < 60
can_access_course = not is_banned
print("Eligible for next topic:", eligible_for_next_topic)
print("Needs attention:", needs_attention)
print("Can access course:", can_access_course)

print("\n")
print("Part-5")

print("True and True and True:", True and True and True)
print("True and False:", True and False)
print("False or True:", False or True)
print("False or False:", False or False)
print("not True:", not True)
print("not False:", not False)

# Short rules:
# 'and' returns the first falsy value or the last value
# 'or' returns the first truthy value or the last value
# 'not' returns the opposite boolean value

print("\n")
print("Part-6")

practice_score = 50
practice_score += 10  
practice_score *=2
print("Final practice score:", practice_score)