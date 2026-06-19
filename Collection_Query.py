#cars=()

cars=[]

name=input("Enter Car Name-: ")
carValue=int(input("Enter Car Value-: "))

cars.append(name)
cars.append(carValue)
print(cars)
if(carValue>=35000):
    print(" You will Get this "),
elif(carValue>=45000):
    print("Yes now You Get That"),
else:
    print("No please Change Brand")

"""
Automobile={
"CarType" : "SUV",
"Features" :("ADAS","selfdrive", "Cruise", "Sunroof"),
"Engine" : ["TSI", "AMT"],
"Model" : "X3"  
}

print(Automobile)
colrsnew=Automobile.update({"colors":["Red","White","Black","Gray"]})
print(Automobile)

carname=input("Enter Car Name-:")
Automobile.update({"CarNames":carname})
print(Automobile)
     

Automobile.values()
print(Automobile.values())
print(Automobile)
if(Automobile["CarType"]=="Scorpio"):
    print("YEs Same Car"),
else:
    print("No Its Not Available")
    
print(Automobile["Features"])



tup_test=(1,2,3,4,2,2,5,6,2,2)
print(tup_test)
print(tup_test.index(4))
print(tup_test.count(2))

"""
