while True :
    income = int (input())
    if income == 0 :
        break
    elif income <= 1000000:
        print (income)
    elif 1000000 < income <= 5000000:
        print(int(income * 0.9))
    elif 5000000 < income:
        print(int(income * 0.8))