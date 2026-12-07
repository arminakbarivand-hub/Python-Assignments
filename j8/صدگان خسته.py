num_1 = int(input())
num_2 = int(input())
if num_1 == num_2 :
    print(f"{num_1} = {num_2}")
else:
    rev_num_1 = int(str(num_1)[-1:])
    rev_num_2 = int(str(num_2)[-1:])
    if rev_num_1 > rev_num_2:
        print(f"{num_2} < {num_1}")
    else:
        print(f"{num_1} < {num_2}")

