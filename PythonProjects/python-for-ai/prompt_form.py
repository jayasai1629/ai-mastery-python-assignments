topic = input("Enter topic: ")
audience = input("Enter audience: ")
tone = input("Enter tone: ")
prompt = f"Explain {topic} to {audience} in a {tone} tone."
print(prompt.strip())
print(len(prompt))

