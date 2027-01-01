print("part-9")
raw_prompt = "   EXPLAIN Python   python   "
print(raw_prompt, len(raw_prompt))
cleaned = raw_prompt.strip().lower().replace("python", "ai")
print(cleaned, len(cleaned))
print("ai" in cleaned, cleaned.count("ai"))
print(cleaned.startswith("explain"))

print("\n")
print("part-9b")

raw_prompt = "  HELLO PYTHON  "
print(raw_prompt, len(raw_prompt))
cleaned = raw_prompt.strip().lower().replace("python", "ai")
print(cleaned, len(cleaned))
print("ai" in cleaned, cleaned.count("ai"))
print(cleaned.startswith("explain"))

print("\n")
print("part-9c")

raw_prompt = " "
print(raw_prompt, len(raw_prompt))
cleaned = raw_prompt.strip().lower().replace("python", "ai")
print(cleaned, len(cleaned))
print("ai" in cleaned, cleaned.count("ai"))
print(cleaned.startswith("explain"))
