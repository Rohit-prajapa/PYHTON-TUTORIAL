class Person:
    name="rahul kumar"
    
    # def changename(self,name):
    #     Person.name=name

    @classmethod
    def changename(cls,name):
        cls.name=name

p1=Person()
p1.changename("rohit prajapati")
print(p1.name)
print(Person.name)