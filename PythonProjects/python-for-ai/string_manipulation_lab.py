print("part-1")

first_name = "teja"
last_name = "mahesh"
age = 29
full_name = first_name + " " + last_name
greeting = f"Hello, {full_name}!"
introduction = f"My name is {full_name} and I am {age} years old."
print(full_name)
print(greeting)
print(introduction)

print("\n")
print("part-2")

separator = "-" * 30
print(separator)

print("\n")
print("part-3")
course_name = "python programming for ai"
print("in lower case:", course_name.lower())
print("in upper case:", course_name.upper())
print("in title case:", course_name.title())

print("\n")
print("part-4")

messy_name = "   Python Learner   "
price = "$19.99"
print("messy_name:", messy_name)
print("price:", price)
print("messy_name:", messy_name.strip())
print("price:", price.strip('$'))

print("\n")
print("part-5")

message = "I love Python programming with Python"
print("Python" in message)
print(message.startswith("I"))
print(message.endswith("Python"))
print(message.find("Python"))
print(message.count("Python"))
# find returns index 7, first Python starts there
# count returns 2, Python appears twice 

print("\n")
print("part-6")

new_message = message.replace("Python", "AI")
print("message:", message)
print("new_message:", new_message)

print("\n")
print("part-7")

name = "Alice"
message_without_f = "Hello {name}"
print(message_without_f)
print(f"Hello {name}")
print("It's Python")
print('It\'s Python')

print("\n")
print("part-8")

raw_text = "   welcome to python programming with python   "
cleaned = raw_text.strip().title().replace("Python", "AI")
print(cleaned)
print(cleaned.count("AI"))


