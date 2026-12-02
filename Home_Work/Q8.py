years = int(input("Enter your year: "))
if years % 4 ==0:
    print("this is a leap year: chek below for more ")
else:
    print("this year is not lear year: chek below ")


count=0
for i in range(2000,2050):
    if i % 4 ==0:
        count+=1
        print(f"{count},{i} year is leap year")
