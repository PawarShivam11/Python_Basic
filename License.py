Licence=[]

Name=input("Enter Licence holder name-:  ")
Age=int(input("Enter your age-: "))
Address=input("Enter License holder Address-:  ")
height=int(input("Enter your height-:"))
weight=int(input("Enter you weight-:"))

print(Licence)
Licence.append(Name)
Licence.append(Age)
Licence.append(Address)
Licence.append(height)
Licence.append(weight)
print(Licence)



if(Age>=18):
    print(Name, "eligible as your age is as per eligibility criteraia-:", Age),
elif(Age<=18):
    print(Name, "not eligibible as your age is not within range of required criteria-:",Age),
else:
    print("Not applicable-:",Age),


if(Address=="null"):
   print(Name," your address is null "),
elif(Address=="Nanded"):
   print(Name,"yes you can come address is ",Address),
elif(Address=="pune"):
   print(Name," You are address is ",Address),
else:
   print(Name,"address not matching as ",Address)




if(height>=5):
    print(Name,"You height is within required range you can apply for licence-:", height),
elif(height<=5):
    print(Name,"Your are not eligible as your height is not witin required range-:", height),
else:
    print("Cannot apply-:", height),


if(weight>=55):
  print(Name, "Your weight can be considered for license-:",weight),
elif(weight<=45):
   print(Name,"Your weight cannot be considered for license issuance-:", weight),
else:
  print("not available-:",weight),


     



