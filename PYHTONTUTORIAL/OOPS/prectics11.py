class Employee:
    def __init__(self,role,department,salary):
        self.role=role
        self.department=department
        self.salary=salary
    
    def showdetails(self):
        print("role",self.role)
        print("department:",self.department)
        print("salary:",self.salary)
    
class Engineer(Employee):
    def __init__(self, name,age):
        self.name=name
        self.age=age
        super().__init__("Engineer","it","750000")


# e1=Employee("accounted","finance","600000")
# e1.showdetails()

engg=Engineer("rohit",90)
engg.showdetails()
