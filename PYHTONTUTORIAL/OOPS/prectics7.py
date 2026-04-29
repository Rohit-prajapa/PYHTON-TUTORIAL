class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def average(self):  #this function  are used to calculate average
        sum=0
        for i in self.marks:
            sum=sum+i
        print("your average is :",sum/3)

    @staticmethod  #it works on the class level
    def hello():
        print("hello")
    
s1=Student("rohit",[99,98,97])
print(s1.marks,s1.name)
s1.average()
s1.hello()


