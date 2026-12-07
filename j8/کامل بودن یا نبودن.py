n = int(input())
sum_numbers = 0
if 2 <= n <= 200000:
    for i in range(1,int((n/2))+1):
        if n % i == 0:
            sum_numbers += i

if sum_numbers == n :
    print("YES")
else : 
    print("NO")
