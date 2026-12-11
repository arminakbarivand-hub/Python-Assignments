lst1 = input().split()
lst2 = input().split()
temp = 0
for i in range(len(lst1)):
    if lst1[i] == lst2[i] == "1":
        temp += 1
print(temp)