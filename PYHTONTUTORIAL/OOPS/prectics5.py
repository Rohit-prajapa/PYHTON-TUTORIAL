class Student:
    college_name="mit adt university pune"
   
    def __init__(self,name,marks,roll_no):
        self.name=name
        self.marks=marks
        self.roll_no=roll_no

s1=Student("rohit",89,38)
print(s1.name,s1.marks,s1.roll_no)

s2=Student("rahul",90,46)
print(s2.name,s2.marks,s2.roll_no)
print(s2.college_name)