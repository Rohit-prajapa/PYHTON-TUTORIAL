n=int(input("enter the marks of the student"))
if(n>=80):
    print("grade:","A")
elif(n>60 and n<80):
    print("grade:","B")
elif(n>=40 and n<=60):
    print("grade:","C")
else:
    print("grade:","D")