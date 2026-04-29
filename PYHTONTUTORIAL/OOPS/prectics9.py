# class person:
#     name="rohit"
    
#     # def changename(self,name):
#     #     self.name=name
#     @classmethod
#     def changename(cls,name):
#         cls.name=name


# p1=person()
# p1.changename("rahul kumar")
# print(p1.name)
# print(person.name)


class Student:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math
        # self.calcpercentage()
    
    # def calcpercentage(self):
    #             self.percentage=str((self.phy+self.chem+self.math)/3)+"%"
    @property
    def percentage(self):
        return str((self.phy+self.chem+self.math)/3)+"%"


s1=Student(67,74,45)
print(s1.percentage)

s1.phy=97
print(s1.percentage)