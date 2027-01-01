service_active = True
question = input("Enter question: ")
max_characters = 80
cleaned = question.strip()
print(len(cleaned))
if not service_active:
    print("Service unavailable")
elif cleaned == "":
    print("Question cannot be empty")
elif len(cleaned) > max_characters:
    print("Question too long")
else:
    print("Question accepted")