# print(1+2)
# print("rohit" + "prajapati")
# print([1,2,3]+[4,5,6])
class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    
    def shownumber(self):
        print(self.real,"i +",self.img,"j ")

num1=Complex(1,3)
num1.shownumber()