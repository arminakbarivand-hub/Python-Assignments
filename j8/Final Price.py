n = int(input())
if 1 <= n <= 1000:
    day1_price = int(input())
    sum_price = day1_price
    if day1_price > 0:
        for i in range (2 , n+1):
            num = int(input())
            sum_price += num

print(sum_price)

