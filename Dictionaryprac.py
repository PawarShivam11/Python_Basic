#Dictionary Practise
Teacher={
    'Name':'Madhavi',
'Education' : 'PHD',
'Designation': "Professor",
"Department": "Marine engineering",     
'Total experience': '12 Years', 
'Joining ID' : 1256,
'student batch': (1996,1997,1998,1999),


}
print(type(Teacher))
Teacher['Name']=["Madhavi M"]
print(Teacher)
print('This is T\n',Teacher)
print('This is Teacher student batch \n',Teacher["student batch"])




