degree = input().split()
temp = 0
for i in degree:
    if i != 0:
        temp += int(i)
    else:
        print("NO")
        break

if temp == 180 :
    print("YES")
else:
    print("NO")