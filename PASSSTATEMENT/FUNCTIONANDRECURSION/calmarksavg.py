a=int(input("enter the marks of math"))
b=int(input("enter the marks of chem"))
c=int(input("enter the marks of phy"))

def average(a,b,c):
    return (a+b+c)/3

print("the agerage marks of the student is ",average(a,b,c))