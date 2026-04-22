# Dictionary With Mutable 
student={
       'id':1,
        'name':'onkar',
        'subject':['Python','Java','SQL'],
        'marks':(99.21,85,80),
        'collageName':'MGM College of CS & IT',
        'address':'Nanded'
}

teacher={ 'name':'Shivam'}
#student["name"]="Onkar"
#student['surname']="Joshi"
#student['marks']=[95,84.23,75]
#print('This is Main Dictionary \n',student)

#print('This is Subject List \n',student['subjects'])
#student['subjects']=['Python','Java','SQL','R']
#print(student)
"""
keyStudent=student.keys()
print('This Are all Keys \n',keyStudent)
print(len(keyStudent))
print(type(keyStudent))

print(student.values())

print(student.get('marks'))
print(student.get('addresss'))
print(student.get('collageName'))
print(student)
print(teacher)
"""
hospital={

        'h_name': 'Apeksha',
        'paitients':(12,25,45,65),
        'subjects':{
            'phy':85,
            'chem':95,
            'math':86
        }

}
print(hospital)
print(hospital['h_name'])
print(hospital['subjects']['math'])
