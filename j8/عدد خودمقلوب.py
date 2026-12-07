n = int(input())
reversed_n = ""
if 1 <= n <= 2 * (10**9):
    for i in range (len(str(n))-1,-1,-1):
        reversed_n += str(n)[i]
if int(reversed_n) == n:
    print("YES")
else:
    print("NO")