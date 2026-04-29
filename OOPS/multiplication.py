class Complex:
    def __init__(self, real,img):
        self.real=real
        self.img=img
    def shownumber(self):
        print(self.real,"i *",self.img,"j")
    
    def __mul____(self,num2):
        newreal=self.real*num2.real
        newimg=self.img*num2.img
        return Complex(newreal, newimg)

num1=Complex(2,5)
num1.shownumber()

num2=Complex(3,5)
num2.shownumber()

num3=(num1) * (num2)
num3.shownumber()