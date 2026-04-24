#input a = 10, b = 20
#output a = 20, b = 10

a = int(input("Enter a value:"))
b = int(input("Enter b value:"))
print(f"Before swap (a, b):{a,b}")

'''temp = a
a=b
b=temp '''

'''a=a+b
b=a-b
a=a-b'''

'''b=b+a
a=b-a
b=b-a'''

a = a*b
b = a/b
a = a/b


print(f"After swap (a, b) :{a,b}")


num = int(input())
print("You engtered",num,sep=":",end="!")
