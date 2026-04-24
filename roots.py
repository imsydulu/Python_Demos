#ax**2+bx+c

a=int(input("Enetr a value:"))
b=int(input("Enetr b value:"))
c=int(input("Enetr c value:"))

#b**2-4*a*c
d=(b**2)-4*a*c
print("d value = ",d)
print(type(d))
root1 = 0
root2 = 0
#(-b+-(d)**0.5)/2a
root1 = (-b+(d**(0.5)))/2*a
root2 = (-b-(d**0.5))/2*a

print(root1,root2)
print(f"Roots:{root1,root2}")


