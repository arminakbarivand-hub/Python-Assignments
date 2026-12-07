n = int(input())
faktoriel = 1
if 1 <= n <= 10:
    for i in range (1,n+1):
        faktoriel *= i
print(faktoriel)
