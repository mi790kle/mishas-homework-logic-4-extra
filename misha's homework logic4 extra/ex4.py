side1: float = float(input("enter side 1: "))
side2: float = float(input("enter side 2: "))
side3: float = float(input("enter side 3: "))
if side1 == side2 and side2 == side3:
    print ("The triangle is equilateral.")
else:
    if side1 == side2 or side1 == side3 or side2 == side3:
        print ("The triangle is isosceles.")
    else:
        print("Not a special triangle")
