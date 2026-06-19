marksList={}

print(marksList,type(marksList),len(marksList))

name=input("Enter Name-: ")
marksList.update({"Name":name})

physics=int(input("Enter Physics Marks -: "))
marksList.update({"Physics":physics})


chemistry=int(input("Enter Chemistry Marks -: "))
marksList.update({"Chemistry":chemistry})


math=int(input("Enter Math Marks -: "))
marksList.update({"Math":math})
print(marksList)
print(type(marksList),len(marksList))
