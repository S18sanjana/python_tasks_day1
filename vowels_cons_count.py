s=input("enter a string: ")
vowels='aeiou'
vowels_are=0
consonents_are=0
s=s.lower()
for letter in s:
    if letter in vowels:
        vowels_are += 1
    elif letter!=vowels:
        consonents_are += 1
print("Vowels_are: ",vowels_are)
print("Consonents_are: ",consonents_are)