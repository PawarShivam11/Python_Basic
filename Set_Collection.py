"""
list1=[]
tuple1=()
dict1={}
set1=set()

print(type(list1),list1)
print(type(tuple1),tuple1)
print(type(dict1),dict1)
print(type(set1),set1)
"""
setdata={1,2,3,4,5,2,3,4,"shivam","onkar","vijay","onkar","vijay"}
print(setdata)

#listset=list(setdata)
#print(listset)
setdata.add('shubham')
print(setdata)

set1=set()
set1.add(1)
set1.add(2)
set1.add(3)
set1.add(4)
set1.add(5)
print(set1)


numset1={1,2,3,4,5,1,2,4}
numset2={1,2,6,7,8,9,10}
print("Numset1 in set \n",numset1)
print("NumSet2 in set \n",numset2)

noduplicate=numset1.union(numset2)
print("No Duplicates in set \n",noduplicate)

onlyduplicates= numset1.intersection(numset2)
print("Only Duplicates in set \n",onlyduplicates)






