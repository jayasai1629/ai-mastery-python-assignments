from tracemalloc import stop


prompt = "Artificial Intelligence"
print(prompt[:10])
print(prompt[-6:])
print(prompt[::2])
print(prompt[::-1])
print(len(prompt))

print("\n")
print("part-5b")

prompt = "Python"
print(prompt[:10])
print(prompt[-6:])
print(prompt[::2])
print(prompt[::-1])
print(len(prompt))

print("\n")
print("part-5c")

prompt = ""
print(prompt[:10])
print(prompt[-6:])
print(prompt[::2])
print(prompt[::-1])
print(len(prompt))

# Q: Explain why slicing can be useful for a text preview, but does not measure AI tokens.
# A: it allows you to extract specific portions of a string, such as the first few characters or the last few characters. 
