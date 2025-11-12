s = input("Enter a string: ")
upper = 0
lower = 0
for char in s:
    if char.isupper():
        upper += 1
    elif char.islower():
        lower += 1
print("Uppercase= ", upper)
print("Lowercase= ", lower)
