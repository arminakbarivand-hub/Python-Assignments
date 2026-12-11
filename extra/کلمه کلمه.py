lst = [ "e","i","u","o","a"]
word = input()
temp = 0 
for i in word:
    if i in lst :
        temp += 1
answer = 2 ** temp
print(answer)
