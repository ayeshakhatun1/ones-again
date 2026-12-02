marks = int(input("Enter your marks:"))
if marks>=0 and marks<=100:
    if marks>=90:
        print("A+")
    elif marks>=80:
        print("A")
    elif marks>=70:
        print("B")
    elif marks>=60:
        print("C")
    elif marks>=40:
        print("D")
    else :
        print("F")
else:
    print("Invalide marks...")