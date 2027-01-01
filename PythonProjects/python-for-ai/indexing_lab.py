text = "PYTHON"
print("part-1")

# Positive indices: 0=P, 1=Y, 2=T, 3=H, 4=O, 5=N
# Negative indices: -6=P, -5=Y, -4=T, -3=H, -2=O, -1=N
print("First character:", text[0])
print("Third character:", text[2])
print("Last character:", text[-1])
print("Second-last character:", text[-2])

print("\n")
print("part-2")

print("text[0:3]:", text[0:3])
print("text[3:6]:", text[3:6])
print("text[0:2]:", text[0:2])
print("text[2:6]:", text[2:6])
print("text[0:6:2]:", text[0:6:2])
# print("text[5:0:-1]:", text[5:0:-1]) 
print("text[::-1]:", text[::-1])  

print("\n")
print("part-3")

# text = "AI"; 
# print(text[2])  # IndexError

text = "AI"
print(text[-1])
print(text[0:2])
print(text[0:10])
# Slice end datina kuda error radu, unnantha varake istundi

print("\n")
print("part-4")

request_id = "AI-2026-0042"
prefix = request_id[0:2]
year = request_id[3:7]
serial = request_id[8:12]

print(f"Prefix: {prefix}")
print(f"Year: {year}")
print(f"Serial: {serial}")

#ML-2027-0199
request_id = "ML-2027-0199"
prefix = request_id[0:2]
year = request_id[3:7]
serial = request_id[8:12]

print(f"Prefix: {prefix}")
print(f"Year: {year}")
print(f"Serial: {serial}")

