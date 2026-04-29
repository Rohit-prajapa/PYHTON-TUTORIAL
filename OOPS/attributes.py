class Student:
    college_name="mit adt university pune"
    name="anonymous" #claa attr

    def __init__(self,name,marks):
      self.name=name #obj attr >class attr
      self.marks=marks
      print("adding new student databases")

s1=Student("rohit",98)
print(s1.name)
print(s1.marks)
print(s1.college_name)
print(s1.name)