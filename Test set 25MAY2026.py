"""
set1=set()
name=input("Enter Name-: ")
set1.add(name)
print(set1)


setData={1,1.1, 1.2, 1.3, 26.98, 36.8, 52.9, 52.0,2,3,4,2,3,4,5,6}
print(setData)
setData.clear()
print(setData)
"""

set1=set()
set1.add(100)
set1.add(299)
set1.add(685)
set1.add(658)
set1.add(965)
set1.add(659)
set1.add(658)
set1.add(965.12)
set1.add(56)
set1.add(12.32)
set1.add(1000000)
set1.add(45.021)
print(set1)
set1.pop()
print(set1)


setdemo=(1,2,3,4,5,6,7,8)

print(setdemo,type(setdemo))
a=0
while a<len(setdemo):
    print(setdemo[a])
    a+=1
