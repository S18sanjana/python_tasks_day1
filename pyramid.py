n=int(input("enter the row size for the pattern: "))
for i in range(n):
    for j in range(n-i-1):
        print(' ',end=' ')
    for j in range(2*i+1):
        print('*',end=' ')
    print()
