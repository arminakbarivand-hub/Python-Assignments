n = int(input())
words_lst = []
if 1<=n<=100:
   words_lst = input().split()

for i in range (len(words_lst)-1,-1,-1):
    print(words_lst[i],end=" ")
