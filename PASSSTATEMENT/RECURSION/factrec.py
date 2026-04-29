n=int(input("enter the number"))
def fact(n):
    if(n==0 or n==1):
        return 1
    else:
      return n*fact(n-1)
    
print("the factorial of the number is",fact(n))