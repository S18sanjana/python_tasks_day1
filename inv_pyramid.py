n=int(input("enter the number: "))
for i in range(n):
    for j in range(n-i):
        print(j+1,end=' ')
    print()