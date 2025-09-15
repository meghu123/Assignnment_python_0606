#TASK1
student_dictonary={'Shivansh':100,'Prafull':90,'Meghana':80,'Kavita':70,'Dipak':60,'Aditya':90}
name=input("enter the name of student for which u want maeks")
if student_dictonary.get(name):
    print(student_dictonary[name])
else:
    print('Student name not found...!!')

