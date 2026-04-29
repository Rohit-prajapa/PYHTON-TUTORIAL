class Student:
    # college_name="mit adt university pune"
    # name="anonymous" #claa attr

    def __init__(self,name,marks):
      self.name=name #obj attr >class attr
      self.marks=marks
      
    def welcome(self):
       print("welcome student",self.name)
    def get_marks(self):
          return self.marks


s1=Student("rohit",98)
s1.welcome()
print(s1.get_marks())
