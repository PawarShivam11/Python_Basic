names="onkar"
ages=29
heights=5.7

hospital=[names,ages,heights]
print("This list is -: ",hospital,"Type of Hospital -: ",type(hospital),"\n length ",len(hospital))
name=input("Enter Your Name-:")
age=int(input("Enter Your age -: "))
height=float(input("Enter Your Height-:"))
#print(name,age,height)
hospital.append(name)
hospital.append(age)
hospital.append(height)
print(hospital,len(hospital))
if(age==29):
    print("Yes He is Eligible your age -: ",age),
else:
    print("No Its Not Well your age -: ",age)


  










