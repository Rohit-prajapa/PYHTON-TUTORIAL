class Student:
    def __init__(self,name,marks,roll_no):
        self.name=name
        self.marks=marks
        self.roll_no=roll_no


s1=Student("rohit",98,38)
print(s1.name,s1.roll_no,s1.marks)


s2=Student("arjun",95,46)
print(s2.name,s2.marks,s2.roll_no)