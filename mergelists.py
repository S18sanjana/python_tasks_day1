list1 = input("Enter elements of first list: ")
list2 = input("Enter elements of second list: ")

merged_list = []
for i in range(len(list1)):
    merged_list.append(list1[i])
    merged_list.append(list2[i])

print("Merged List= ", merged_list)
