height: float = float(input("Enter a height: "))
base: float = float(input("Enter a base: "))
while height < 0 or base <0:
    if height < 0:
        height = float(input("incorrect height, try again: "))
    else:
        base = float(input("incorrect base, try again: "))
else:
    print("the area is ", height*base/2)