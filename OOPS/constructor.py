class Student:
 college_name="mit adt university pune"
#parametrized constructor
 def __init__(self,name,marks):
     self.name=name
     self.marks=marks
     print("adding new student in database ")

s1=Student("rohit prajapati",90)
print(s1.name)
print(s1.marks)

s2=Student("mohit prajapati",98)
print(s2.name)
print(s2.marks)
print(s2.college_name)