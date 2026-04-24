#weather  = "rainy"
weather = input()
day_state = input("enter the day time: ")
light_state = input("enter the light status:")

if weather == "rainy":
    print("no match today----")
elif weather =="sunny":
    print("match is there today")
elif weather=="night":
    print("match can happen under the fled lights")
    if light_state == "on":
        print("there is a match")
    else:
        print("mo match")
else:
    print("match stopped")
    

print("----code end-----")