kalamat = ["o","i","e","a","u"]
count = 0
word = input().lower()
if len(word) == 6 :
    for i in word:
        if i in kalamat :
            count += 1

print (2 ** count)