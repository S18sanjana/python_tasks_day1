s=input("enter a string: ")
s=s.replace(" ","").lower()
if s==s[::-1]:
    print("palindrome")
else:
    print("not a palindrome")