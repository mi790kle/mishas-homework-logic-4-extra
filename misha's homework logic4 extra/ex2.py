i: int = 0
dannys_grade: int = int(input("Enter Danny's Grade: "))
while dannys_grade < 0 or dannys_grade > 100:
    dannys_grade = int(input("Invalid grade,enter Danny's Grade: "))
else:
    grade: int = int(input("Enter Grade: "))
    while 0 <= grade <= 100:
        if grade > dannys_grade:
            i += 1
            grade = int(input("Enter Grade: "))
        else:
            grade = int(input("Enter Grade: "))
    else:
        if i == 0:
            print("Danny is the best")
        else:
            print("Maybe next time, Danny")
