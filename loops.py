num1 = int(input("Enter the num1 Value: "))
num2 = int(input("Enter the num2 Value: "))
num3 = int(input("Enter the num3 Value: "))
operator = input("Give the operator: ")

if operator=="+":
    sum = num1+num2+num3
    print("Sum: ",sum)
elif operator=="*":
     multi = num1*num2*num3
     print("Multification :",multi) 
elif operator == "-":
    sub = num1-num2
    print("Subtraction:",sub) 
else:
    print("invalid operator-------")
    
print("=====conde ended========")              