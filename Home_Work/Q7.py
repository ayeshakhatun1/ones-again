first_number =int(input("Enter your first number: "))
second_number =int(input("Enter your second number: "))
third_number =int(input("Enter your third number: "))
if first_number>(second_number)>(third_number):
    print(f"{first_number} first number is leargest number..")
elif first_number<(second_number)>(third_number):
    print(f"{second_number} second number is leargest number..")
elif first_number<(second_number)<(third_number):
    print (f"{third_number} third number is leargest number..")
else:
    print(f"{first_number}={second_number}={third_number} All three are the sem..")