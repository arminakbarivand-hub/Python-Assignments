word = input()
for i in range (len(word)):
    print(f"{(i+1)*word[i]}{word[i+1:]}")