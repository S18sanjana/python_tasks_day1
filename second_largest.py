I=list(map(int,input("enter the list of values: ")))
largest = sec_largest = float('-inf')
for num in I:
    if num > largest:
        sec_largest = largest
        largest = num
    elif num > sec_largest and num != largest:
        sec_largest = num
print("Second largest:",sec_largest)
