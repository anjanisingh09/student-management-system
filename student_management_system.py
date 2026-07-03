#Student Management System
#Created by: Anjani
#Features: Add, View, Search, Update, Delete, Count
class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
    def display(self):
        print("Name:",self.name)
        print("Roll no:",self.roll_no)
        print("Marks:",self.marks)
students=[]
while True:
    print("1.Add Students")
    print("2.View Students")
    print("3.Search Students")
    print("4.Update Student's marks")
    print("5.Delete Students")
    print("6.Count Total Students ")
    print("7.Exit")
    choice=int(input("Enter your choice:"))
    if(choice==1):
        name=input("Enter name:")
        roll=int(input("Enter roll no:"))
        marks=int(input("Enter marks:"))
        s=Student(name,roll,marks)
        found=False
        for stud in students:
           if(roll==stud.roll_no):
               found=True
               break
        if found:
               print("Students already exists")
        else:
               students.append(s)
               s.display()
    elif(choice==2):
        if len(students)==0:
            print("No students found")
        else:
            for stud in students:
                stud.display()
            
    elif(choice==3):
        rolln=int(input("Enter student's roll no:"))
        found=False
        for stud in students:
            if(rolln==stud.roll_no):
                stud.display()
                found=True
                break
        if not found:
            print("Student does not found")
    elif(choice==4):
        rolln=int(input("Enter student's roll no:"))
        found=False
        for stud in students:
            if(rolln==stud.roll_no):
                stud.marks=int(input("Enter new marks:"))
                found=True
                break
        if not found:
            print("Student does not found")    
    elif(choice==5):
        rolln=int(input("Enter student's roll no:"))
        found=False
        for stud in students:
            if(rolln==stud.roll_no):
                students.remove(stud)
                found=True
                break
        if not found:
            print("Student does not found")   
    elif(choice==6):
        count=len(students)
        print("There are",count,"students")

    elif(choice==7):
        break 