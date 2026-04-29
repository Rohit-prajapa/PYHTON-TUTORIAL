# class Student:
#     def __init__(self,name,marks,roll_no):
#         self.name=name
#         self.marks=marks
#         self.roll_no=roll_no

# s1=Student("rohit",90,38)
# print(s1.name,s1.marks,s1.roll_no)


class Account:
    def __init__(self,acc_no, acc_pass):
        self.__acc_no=acc_no
        self.__acc_pass=acc_pass
    
    def reset_password(self):
        print(self.__acc_pass)

acc1=Account("abcd","1234")
print(acc1.reset_password())


