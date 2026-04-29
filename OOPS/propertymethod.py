class Student:
    def __init__(self, phy,chem,math):
     self.phy=phy
     self.chem=chem
     self.math=math
     
    # def calcpercentage(self):
    #  self.percentage=(self.phy+self.chem+self.math)/3

    @property
    def percentage(self):
       return (self.phy+self.chem+self.math)/3
    
stu1=Student(90,98,97)
print(stu1.percentage)

stu1.phy=86

print(stu1.percentage)