n = int(input())
sum_numbers = 0
if 2 <= n <= 100:
    for i in range(1,n):
        if i%2 == 1:
            sum_numbers+=i

print(sum_numbers)
