num: float = float(input("enter a number: "))
prev_num = None
while prev_num != num:
    prev_num = num
    num = float(input("enter a number: "))
else:
    print("two equals!")