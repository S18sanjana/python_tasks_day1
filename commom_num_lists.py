list1=list(map(int,input("enter list1 values: ")))
list2=list(map(int,input("enter list2 values: ")))
common_list=[]
for i in list1:
    if i in list2:
        common_list.append(i)
print(common_list)
