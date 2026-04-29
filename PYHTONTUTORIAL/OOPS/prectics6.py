class Student:
    college_name="mit adt university pune"
   
    def __init__(self,name,marks,roll_no):
        self.name=name
        self.marks=marks
        self.roll_no=roll_no

    def get_marks(self):
        return self.marks
    
    def welcome(self):
        print("welcome student",s1.name)

s1=Student("rohit",89,38)
print(s1.name,s1.marks,s1.roll_no)
s1.welcome()
print(s1.get_marks())