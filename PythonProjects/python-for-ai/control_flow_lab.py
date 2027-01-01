# rules priority: service unavailable,empty question, too long, accepted. 
# Test table: normal accepted, blank empty, >80 too long, inactive unavailable.

service_active = True
question = "What is AI?"
max_characters = 80
cleaned = question.strip()
print(service_active)
print(cleaned != "")
print(len(cleaned) <= max_characters)