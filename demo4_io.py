#input statemnets
'''i = int(input("Enter the value of i:  "))

float_val = float(input("Enetr the float value:"))

name = input("enter the name: ")

val = int(input("enter the value: "))

print("value = ",name, "value is = ",val)
print(name,i,val,sep="_",end="::")
print("Given float vlaue",float_val,sep="=",end="!")
'''
a=input()
x,y,z = a.split(" ")
sum = int(x)+int(y)+int(z)
print(sum)
print(x,y,z)
print(type(x),type(y),type(z))

person = input("Enetr name and age of a person: ")
name,age=person.split(",")
print("Name:",name,",Age:",age,sep="")   