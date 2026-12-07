numbers = []
while True :
    num = int(input())
    if num == 0:
        break
    else:
        numbers.append(num)

for i in range (len(numbers)-1 , -1 , -1):
    print(numbers[i])
